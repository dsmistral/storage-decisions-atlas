---
title: "Choosing a string type: String vs &str vs Box<str> vs Cow vs Arc<str>"
number: 1
objectives:
  - read each string type's memory layout and predict its size and clone cost
  - run the measured trade (size, clone, Option layout, SSO) instead of a habit
  - hide the choice behind an API that can be revisited
---

# Choosing a string type: `String` vs `&str` vs `Box<str>` vs `Cow` vs `Arc<str>`

*Decision point:* **DP-RS-1**.

## Hook

In Python, a string is a string: one type, one decision made for you. Rust
hands you the decision instead, and it looks like pedantry until a profiler
disagrees. The Sentry Rust SDK team profiled their overhead and found
string cloning and freeing on the hot paths, because every event carries a
copy of the scope's tags (case RS-20). At the other end of the scale,
Cloudflare's 1.1.1.1 resolver found that per-entry constant factors,
multiplied across billions of cache entries, cost about **100 TB** of
memory (case RS-02). Same lesson at both scales: in Rust, the string type
is a memory-layout decision, and the layout is measurable.

## The ways

**`&str`** - a borrowed view: pointer plus length, no ownership:

```rust
fn greet(name: &str) {           // the parameter default
    println!("hello {name}");
}
```

**`String`** - owned and growable: pointer + capacity + length:

```rust
let owned: String = name.to_uppercase();   // allocates, can grow
```

**`Box<str>`** - owned and fixed: pointer + length, no capacity field:

```rust
let fixed: Box<str> = owned.into_boxed_str();   // drops the spare capacity
```

**`Cow<str>`** - clone-on-write: borrowed usually, owned when it must be:

```rust
use std::borrow::Cow;
fn normalize(s: &str) -> Cow<'_, str> {
    if s.contains(' ') { Cow::Owned(s.replace(' ', "_")) }
    else { Cow::Borrowed(s) }        // the common case: no allocation
}
```

**`Arc<str>`** - shared, immutable, O(1) clone:

```rust
let shared: Arc<str> = tag.as_str().into();    // clone bumps a count
```

**Small-string-optimized types** (`smol_str`, `compact_str`): short text
lives inline, no heap at all:

```rust
use smol_str::SmolStr;
let tag = SmolStr::new("region=euc1");    // 23 bytes inline, O(1) clone
```

## Why they differ

The type *is* the layout. A `String` is three machine words (pointer,
capacity, length): 24 bytes, plus a heap allocation holding the bytes. A
`&str` or `Box<str>` is two words (pointer, length): 16 bytes. `Arc<str>`
can shrink to one word (8 bytes, case RS-20's measurement of `arcstr`)
because the reference counts live in an allocation header shared by all
clones. `smol_str` stays 24 bytes wide but stores up to 23 bytes inline and
clones in O(1). Case RS-20 measured the whole field:

| Type | `size_of` | Clone | SSO |
| --- | --- | --- | --- |
| `String` | 24 B | O(n) copy | none |
| `Arc<str>` | 16 B | O(1) | none |
| `arcstr` | 8 B | O(1) | none |
| `smol_str` | 24 B | O(1) | 23 bytes |

Total memory for $N$ live strings of mean length $\overline{L}$ is then a
two-term sum:

$$ M(N, T) \approx N \cdot \text{size\_of::<T>}() \;+\; N \cdot h(T, \overline{L}), \qquad h = \overline{L} \text{ for owned copies, } 0 \text{ for shared or inline.} $${#eq-string-memory}

Both terms scale with $N$, which is RS-02's lesson at datacenter scale:
per-entry constants, multiplied by billions of entries, were the 100 TB.
Whether the second term exists at all is the clone story: a `String` clone
allocates and copies $\overline{L}$ bytes; an `Arc<str>` or `smol_str`
clone touches a counter. If strings are cloned per event, per request, or
per cache entry, clone cost *is* memory and CPU cost.

**No free lunch.** The measured table has a punchline: SSO types are not
Option-optimized (`Option<SmolStr>` is wider than 24 bytes), and the small
types lack SSO. `Option<String>` is free (the null pointer is the niche)
but `Option<Arc<str>>` saves 8 bytes. You cannot maximize every column at
once; you pick the column your workload multiplies.

**And the API answer: wrap it.** RS-20's conclusion is not "use smol_str"
but hide the choice behind an opaque newtype, so the trade can be revisited
when the workload or the ecosystem changes, without breaking every caller.
The same instinct as Python's `__slots__` measurement (case PY-04): the
per-instance decision matters, and it should be changeable.

![Five string layouts drawn to scale: String's three words plus heap copy, the two-word borrowed and boxed views, arcstr's single pointer into a shared header, and smol_str's 23-byte inline storage; measured sizes and clone costs from case RS-20.](assets/fig-01-string-layouts.svg)

## Decision rule

- Parameters → **`&str`**. Borrow, do not force a copy on the caller.
- Owned, will grow or be returned from building → **`String`**.
- Owned, fixed after construction → **`Box<str>`** (drops the capacity
  field).
- Usually borrowed, occasionally owned → **`Cow<str>`**.
- Shared immutable text, cloned often → **`Arc<str>`**.
- Small strings cloned per event/message → an **SSO type** such as
  `smol_str` (RS-20's measured pick for exactly this shape).
- Whatever you pick for a public API → **wrap it in a newtype** so the
  trade stays revisitable (RS-20).
- Before any of it: multiply. $N \times$ per-entry size is the story at
  scale (RS-02).

## From the field

- **RS-20**: the whole string-type field measured: String 24 B, `Arc<str>`
  16, `arcstr` 8, `smol_str` 24 with 23-byte SSO and O(1) clones; SSO types
  are not Option-optimized; conclusion: newtype wrapper.
- **RS-02**: ~100 TB saved in the 1.1.1.1 cache by amortizing per-entry
  overhead across billions of entries; the same equation, datacenter scale.
- **PY-04** (cross-volume): the per-instance memory instinct is not Rust
  specific; `__slots__` measured 40-60% per-instance savings in Python.
  Layout decisions are where memory is won.

## Checks

1. A struct holds 50 million optional string tags, cloned once per event.
   Compute the two terms of eq. @eq-string-memory for `String`,
   `Arc<str>`, and `smol_str` at $\overline{L} = 12$. Which wins, and why
   does `Option` matter to the answer?
2. Why is `Option<String>` free but `Option<SmolStr>` not? What is a
   "niche"?
3. A teammate wants `Box<str>` everywhere "because it is smaller". When is
   that wrong? (Think about what the capacity field buys.)
4. Case RS-02 saved 100 TB without changing the string type. What does that
   tell you about where to look first when memory dominates?

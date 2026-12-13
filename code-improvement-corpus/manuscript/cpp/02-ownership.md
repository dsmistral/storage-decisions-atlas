---
title: "Ownership: raw pointers vs unique_ptr vs shared_ptr vs references"
number: 2
objectives:
  - name the cost of each ownership choice in instructions and allocations, not adjectives
  - use shared_ptr correctly when co-ownership is real: const-ref passing, make_shared, weak_ptr for cycles
  - treat ownership as a documented property of every interface boundary
---

# Ownership: pointers you can count

*Decision point:* **DP-CPP-2**.

## Hook

Two function signatures that look like interchangeable style:

```cpp
void by_value(std::shared_ptr<Config> cfg);   // copy: atomic increment
void by_ref(const std::shared_ptr<Config>&);  // no counter traffic
```

Called one million times in a loop, the first took 3,616 microseconds and
the second 2 microseconds (case CPP-21). The difference is not the
signature; it is ownership. Passing a `shared_ptr` by value makes the
caller a co-owner, and co-ownership is paid for in atomic operations on a
shared counter, per copy, on every call.

Ownership in C++ is not a style debate. It is the choice of which
instructions run and which allocations happen, and it is measurable down
to the allocation count. This chapter walks the choices from cheapest to
most expensive and gives the rule for when the expensive one is worth it.

## The ways

**Automatic storage** - the default that is not a pointer at all:

```cpp
void f() {
  Config cfg;          // lives on the stack, dies at scope exit
  cfg.reload();
}                      // destructor runs; no heap, no counter
```

**unique_ptr** - sole owner. Movable, not copyable, so ownership transfer
is explicit:

```cpp
auto cfg = std::make_unique<Config>();
auto cfg2 = std::move(cfg);   // ownership moves; cfg is now null
```

**shared_ptr + weak_ptr** - co-ownership through a control block holding
an atomic reference count:

```cpp
auto cfg = std::make_shared<Config>();
std::shared_ptr<Config> also = cfg;   // atomic ++ on the shared count
std::weak_ptr<Config> observer = cfg; // no ownership, no ++; lock() to use
```

**references and raw pointers** - non-owning views. A reference or a bare
`T*` says "someone else owns this; I just look at it":

```cpp
void print(const Config& cfg);   // borrows, owns nothing
Config* find_cfg();              // raw pointer: ownership must be documented
```

## Why they differ

**Sole ownership compiles away.** A `unique_ptr` has no counter and no
control block: its destructor is the object's destructor, its move is a
pointer swap, and the compiler sees the whole lifetime. That is the
mechanical sense in which it approaches the cost of the raw pointer it
replaces: the safety is in the type system, not in runtime bookkeeping.
The same is true of references and of the stack object itself. What all
of these have in common is that *exactly one* thing owns the object, so
nothing needs to be counted.

**Co-ownership is counted, atomically.** A `shared_ptr` is two pointers:
one to the object, one to a control block whose reference count is
atomic, because co-owners may live on different threads. Every copy
increments it, every destruction decrements it, and the last decrement
frees the object. Per call, receiving a `shared_ptr` by value costs an
increment now and a decrement at scope exit:

$$ C_{\text{pass}}(n) \;=\; n\,(C_{\text{inc}} + C_{\text{dec}}) \qquad\text{vs}\qquad C_{\text{ref}}(n) \;\approx\; 0 $${#eq-shared-count-cost}

With $n$ = 999,999 calls, the measured pair is 3,616 microseconds by
value against 2 microseconds by const reference (case CPP-21), so the
increment-plus-decrement pair dominates the call itself. @eq-shared-count-cost
is why the idiom exists: pass shared pointers by const reference unless
the receiving thread will outlive the call and genuinely needs to keep
the object alive.

**Construction is where allocations hide.** The constructor idiom most
code writes first allocates twice:

```cpp
std::shared_ptr<Config> cfg(new Config);   // two allocations: object + control block
auto cfg = std::make_shared<Config>();     // one allocation, object and block contiguous
```

Measured on 100,000 objects in a vector (case CPP-21): 200,003
allocations and 4,873,728 bytes through the constructor, 100,003
allocations and 4,073,728 bytes through `make_shared`. One allocation per
object is also better for the cache: the object and its control block are
adjacent instead of in two random heap locations. The same chapter of the
story has a caveat: because `make_shared` fuses the object with its
control block, a `weak_ptr` observer keeps the *object's* memory alive
until all weak owners die, even after every strong owner is gone. For a
large object with long-lived observers, the two-allocation layout is the
correct one.

![Left: the constructor allocates object and control block separately (two allocations per object, 200,003 allocs per 100k objects); make_shared fuses them into one allocation (100,003 allocs). Right: passing a shared_ptr one million times, by value 3,616 microseconds vs by const reference 2 microseconds (case CPP-21).](assets/fig-02-ownership-costs.svg)

**The count never reaching zero is a leak.** Two objects that own each
other through `shared_ptr` are a reference cycle: the destructors never
run, no matter how far out of scope you go (case CPP-21 demonstrates it
in seven lines). `weak_ptr` breaks the cycle by pointing without owning;
its `lock()` is the only thread-safe way in, and the caller must check
for null.

**Why the default matters.** The costs above are the mechanical ones. The
design cost is larger: a `shared_ptr` makes the heap object effectively a
global variable, reachable and kept alive from anywhere, which is why the
measured record treats "shared by default" as an anti-pattern (case
CPP-21). Chromium drew the same conclusion from the bug side: its
MiraclePtr (case C-09) mechanically rewrites raw pointers to enforce
ownership discipline at scale, because the bug classes it targets
(case C-05) are exactly what unowned or ambiguously owned pointers
produce. And allocation itself has its own measured ladder (C volume
chapter 02, C++ chapter 01's allocation work, cases C-13 and CPP-20):
every heap pointer you do not create is an allocation you do not pay for.

## Decision rule

- **Default: automatic storage.** If no pointer is needed, no ownership
  question exists.
- **One owner: `unique_ptr`**, with `std::move` making transfer visible at
  the call site.
- **Looking, not owning: references or raw pointers as views**, with
  ownership documented at every boundary: who deletes this, and when.
- **Genuinely shared lifetime: `shared_ptr`, used correctly** (case
  CPP-21): construct with `make_shared` (one allocation), pass by const
  reference, break cycles with `weak_ptr`, and think twice when a large
  object has long-lived weak observers.
- **Shared caches and async frameworks are the honest use cases**: a
  cache whose producers are not the only owner, and Boost.Asio-style
  environments where ownership really is shared.
- **`shared_ptr` as a default habit is the anti-pattern**: it converts a
  lifetime question into atomic traffic and a possible cycle.

## From the field

- **CPP-21** (primary measurement, code and output in the post): the
  per-copy atomic cost (3,616 vs 2 microseconds over a million calls),
  the allocation count (200,003 vs 100,003), the seven-line cycle leak,
  and the make_shared + weak_ptr lifespan caveat; also presented at
  Core C++ 2022.
- **C-09** (primary): Chromium's MiraclePtr, the fleet-scale mechanical
  enforcement of exactly this discipline.
- **C-05** (primary): the memory-safety bug classes that ambiguous
  ownership produces.
- Cross-reference: C volume chapter 02 and cases C-13/CPP-20 measure the
  allocation cost each owned object carries; C++ chapter 01 measures what
  happens when the ownership machinery meets the exception path.

## Checks

1. Using @eq-shared-count-cost, explain why the by-value signature cost
   3,616 microseconds while the const-reference signature cost 2 over the
   same million calls (case CPP-21). What exact operations does the
   by-value version add per call?
2. A codebase constructs shared pointers with
   `std::shared_ptr<T>(new T)` everywhere. Using the measured allocation
   counts in case CPP-21, state what changes when they move to
   `make_shared`, and name the one situation where the old layout is
   actually preferable.
3. Two classes hold `shared_ptr` members pointing at each other, and a
   reviewer says "the pointers will clean up when the function exits."
   Using case CPP-21, what actually happens, and what is the fix?
4. Case C-09 exists because Chromium chose mechanical enforcement of
   ownership over per-reviewer vigilance. What does that imply about how
   reliably humans track ownership in a 10-million-line codebase?

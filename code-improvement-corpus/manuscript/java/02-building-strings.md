---
title: "Building strings: + vs StringBuilder vs StringBuffer"
number: 2
objectives:
  - explain what immutability charges for each concatenation and where the quadratic trap hides
  - write + where it is already optimal and reserve StringBuilder for accumulation loops
  - re-verify string-folklore after JDK upgrades, because the implementation moved under the idiom
---

# Building strings: `+`, `StringBuilder`, and the quadratic trap

*Decision point:* **DP-JV-2**.

## Hook

Every Java programmer learns the same rule: "`+` creates a hidden
StringBuilder, so use StringBuilder explicitly." For JDK 8 that rule was
true. Since JDK 9 it is false, and measurably so: javac no longer emits
StringBuilder chains for `+`; it emits an `invokedynamic` call that lets
the JDK choose and retune the strategy at runtime, and the OpenJDK
team's tuning rounds since then posted real wins, including 60 to 70
percent less time in substantial startup tests (case JV-12).

But one part of the old rule survives measurement, and it is the part
that matters: in an *accumulation loop*, where the string grows every
iteration, immutability charges you quadratically no matter how clever
the concatenation strategy is. A JMH benchmark on JDK 16 (case JV-13)
puts the reused-StringBuilder version 5.2x ahead at 100 iterations and
11x ahead at 400, with the gap widening as n grows.

So the chapter's job is to separate the part of the folklore that died
(small `+` is slow) from the part that was always true (accumulating
into an immutable string is quadratic).

## The ways

**`+` in an expression** - the readable default, and since JEP 280 a
runtime-optimized operation:

```java
String url = base + "/api/" + version + "/items?id=" + id;  // fine
```

**StringBuilder, reused across iterations** - the accumulation workhorse:

```java
StringBuilder sb = new StringBuilder();   // ONE builder, outside the loop
for (Order o : orders) {
    sb.append(o.id()).append(',').append(o.total()).append('\n');
}
String csv = sb.toString();               // linear in total output size
```

**StringBuilder, re-created per iteration** - what the compiler used to
emit for `+`; the benchmark's control group (case JV-13):

```java
for (int i = 0; i < n; i++) {
    s = new StringBuilder().append(s).append(1).toString();  // still quadratic
}
```

**StringBuffer** - StringBuilder with synchronization, from the
pre-concurrent era; only for code that genuinely shares a mutable buffer
across threads, which is rare and worth questioning.

**String.join / String.format** - for joining a known list of parts, and
for templated output respectively; `join` is both clearer and cheaper
than a manual loop over a known collection.

## Why they differ

**Immutability is the bill.** Strings cannot grow, so every
concatenation copies. An expression with a few parts copies those parts
once: constant work, and `+` does it with runtime-tuned machinery
(JV-12). An *accumulation* loop copies the whole prefix every iteration:
the first append copies 1 character, the second 2, and so on, giving the
arithmetic series:

$$ C_{\text{loop}}(n) \;=\; \sum_{i=1}^{n} |s_i| \;\approx\; \frac{n^2 - n}{2}\,c \qquad\text{vs}\qquad C_{\text{SB}}(n) \;\approx\; n\,c $${#eq-concat-cost}

where $c$ is the per-character copy cost and $n$ the iteration count.
Equation @eq-concat-cost is why the benchmark's shape is the finding:
the reused StringBuilder grows its buffer geometrically and appends
linearly, while both `+` and the per-iteration builder re-copy the
accumulator. Measured on JDK 16 with JMH (case JV-13): at $n = 100$,
reusing the builder ran 4.94M ops/s against 0.94M for `+` (5.2x); at
$n = 400$, 1.40M against 0.13M (11x). The `+` and re-created-builder
variants slowed by 7.3x when $n$ grew 4x, close to the quadratic
prediction once additive costs and optimized array copying are counted.

![The two shapes: an accumulation loop that re-copies the whole prefix each
iteration grows quadratically; one reused StringBuilder appends linearly.
JMH markers at n=100 (5.2x) and n=400 (11x).](assets/fig-02-concat-quadratic.svg)

**Why the implementation moved (and why your idioms should too).** Under
JDK 8, javac baked the StringBuilder strategy into every call site's
bytecode, so the JDK could never improve concatenation without
recompiling the world. JEP 280's indified concat bootstraps each call
site to a MethodHandle expression tree (mixers, prependers,
newArray) that the JDK re-optimizes per release (case JV-12): a JDK 12
retune alone took 10 ms off a 131 ms startup test, later strategies
showed 60 to 70 percent less time in substantial startup tests, and a
few microbenchmarks regressed where the implementation deliberately
falls back to the simple StringBuilder strategy. The measured rule:
`+` is not a StringBuilder in disguise, it is a *versioned runtime
operation*, and benchmarks from the JDK 8 era do not describe modern
JVMs. Code pinned to old behavior with `-XDstringConcat=inline` keeps
the old bytecode.

**This is the same trap as the Python volume's string chapter.** Python
chapters 03 and 09 measured the identical accumulation shape: `str +=
x` in a loop hitting the same quadratic copy, with the same fix (an
append-shaped builder: list + join, or io.StringIO). The languages
differ; the cost model, @eq-concat-cost, does not.

**Where the allocation doctrine meets this one.** JV-03's rule (reduce
the allocation rate before tuning anything else) is why the reused
builder wins beyond the copying: one growing buffer instead of two
objects (builder plus result String) per iteration, times $n$.

## Decision rule

- **A few parts, no loop: write `+`.** It is the readability default,
  and since JDK 9 it is runtime-optimized (case JV-12). Do not
  pre-optimize it into a builder.
- **Accumulating in a loop with unknown or large $n$: one StringBuilder,
  created outside the loop, appended inside** (case JV-13). The
  essential word is *reused*: a builder created per iteration is the
  quadratic control group.
- **Known collection of parts: String.join** (or `String.format` for
  templates); clearer and cheaper than a hand-rolled loop.
- **StringBuffer: only for a buffer genuinely shared across threads**,
  which is almost never the modern design; prefer a builder owned by
  one thread.
- **After a major JDK upgrade, re-verify your string micro-folklore**
  (case JV-12): the implementation is versioned now, and the old
  benchmarks measure a strategy the runtime no longer uses.

## From the field

- **JV-12** (primary, OpenJDK performance team): JEP 280's indified
  concat, the retune history, and the measured wins; the case that
  inverted the "`+` is a hidden StringBuilder" folklore.
- **JV-13** (primary measurement, JMH code in the post): the quadratic
  trap on modern JDK: 5.2x and 11x for the reused builder at $n = 100$
  and $n = 400$, with the arithmetic-series explanation and the
  optimized-copy caveats.
- **JV-03** (primary talk + secondary notes): the allocation-rate
  doctrine that makes the reused builder win twice over.
- Cross-reference: the Python volume's building-strings chapter is the
  same cost model in a different runtime, and the C volume's allocation
  chapter shows the escape hatch C programmers reach for when
  accumulation buffers must not copy: amortized geometric growth.

## Checks

1. Rewrite `s = s + part;` inside a loop that may run 100,000 times.
   Using @eq-concat-cost, state how many characters the original copies
   in total and how many the fixed version does.
2. A teammate replaces every `+` in a logger call with a StringBuilder.
   Using case JV-12, what did they probably get wrong about modern `+`?
3. The benchmark shows the `+` and per-iteration-builder variants
   slowing by 7.3x when $n$ grows 4x, not the full 16x that pure
   quadratic predicts. What does that tell you about measuring versus
   deriving complexity?
4. Why does JEP 280's design make string concatenation performance a
   *JDK version* property rather than a bytecode property? Name the one
   flag that pins old behavior.

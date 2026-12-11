---
title: "Sequences: eager lists vs generators vs itertools"
number: 7
objectives:
  - state what a generator actually stores instead of a list
  - read the measured size and speed trade before choosing laziness
  - compose pipelines that hold one item per stage, not one list per stage
---

# Sequences: eager lists vs generators vs itertools

*Decision point:* **DP-PY-13**.

## Hook

Two lines that compute the same number:

```python
total = sum([x * x for x in range(limit)])   # builds a list first
total = sum(x * x for x in range(limit))     # yields one square at a time
```

One space between characters decides whether your program materializes a
list of every square before summing, or holds a single suspended frame. At
`limit = 10_000` the difference is a rounding error. At `limit = 100_000_000`
one version dies, and it is not the version you might guess from reading
about "slow generators". The choice between them is a memory-model decision,
not a style one.

## The ways

**Eager list** - everything, now, indexable and re-usable:

```python
squares = [x * x for x in range(n)]
best = max(squares)      # second pass is free
del squares              # memory stays held until you say so
```

**Generator expression** - one value on demand, single pass:

```python
total = sum(x * x for x in range(n))
```

**`yield` function** - laziness with a name and a docstring:

```python
def parse_logs(paths):
    for path in paths:
        with open(path) as f:
            for line in f:
                if line.startswith("ERROR "):
                    yield parse_error(line)
```

**itertools pipelines** - lazy building blocks, composed:

```python
import itertools
errors = itertools.islice(parse_logs(paths), 100)   # first 100, still lazy
```

**`map`/`filter` views** - iterators in Python 3, not lists:

```python
ids = map(str.strip, open("ids.txt"))     # nothing read yet
```

**Streaming the file itself** - the oldest lazy pipeline of all:

```python
for line in open("huge.log"): ...         # not f.readlines()
```

## Why they differ

A list is a materialized sequence: all elements exist at once, which is why
you can index it, take its length, and iterate it twice. A generator is a
suspended frame: it holds the code position and the local variables needed
to produce the *next* value, nothing more.

Measured on 10,000 integers (case PY-19): the list comprehension occupies
**87,624 bytes**; the generator expression **88 bytes**. That is the whole
story of laziness in one pair of numbers. The same measurement shows the
price: summing via the list comprehension took **2.74-2.91 s** against
**4.15-4.16 s** for the generator, because every `next()` call crosses a
frame boundary. Lists are the fast path; generators buy a ~1000x smaller
footprint with a speed surcharge.

Line-level memory profiling makes the same point (case PY-20): at a limit
of 10,000, the generator line's increment is **0.0 MiB** while the list
comprehension's is **0.3867 MiB**; at 100,000 it is **0.4219 MiB**. The
profiler run also caught something subtler: the big temporary list kept
*triggering garbage collection*, visible as memory handed back at unrelated
lines. Temporary lists cost memory twice, in footprint and in GC cycles.

For a pipeline of $k$ stages each transforming $n$ items of per-item weight
$w_k$, the peak memory difference is structural:

$$ M_{\text{eager}} \approx n \cdot \sum_k w_k, \qquad M_{\text{lazy}} \approx \sum_k w_k. $${#eq-pipeline-memory}

An eager pipeline holds every stage's output list simultaneously: parse a
million lines, then filter to a list, then map to a list, and you are
carrying three full lists. A lazy pipeline holds one item *per stage*: the
million-row input never exists as a whole.

![An eager pipeline materializes a full list after every stage, so peak memory grows with every transformation; a lazy pipeline holds one item in flight per stage, so peak memory is independent of n.](assets/fig-07-pipeline-memory.svg)

## Decision rule

- Large or unbounded input, single pass → **generator or itertools
  pipeline**. Constant memory (eq. @eq-pipeline-memory), PY-19/PY-20.
- You need `len()`, indexing, or multiple passes → **list**. Laziness
  cannot be iterated twice; a generator is spent after one pass.
- Small, known-size data → **whichever reads better**. The measured speed
  gap is real (PY-19) but irrelevant at small $n$.
- A hot pipeline stacking temporary lists → **compose lazily**; the
  footprint win doubles as a GC win (PY-20).
- Millions of live objects regardless of shape → shrink the objects
  themselves too: `__slots__` measured 40-60% per-instance (PY-04), and
  Instagram's whole efficiency program was won on memory frugality (PY-08).

## From the field

- **PY-19**: 87,624 vs 88 bytes for the same 10,000 values; 2.75-2.91 s vs
  4.15-4.16 s for the same sum. Both halves of the trade, measured.
- **PY-20**: line-level proof that the generator line costs nothing and the
  list line costs 0.39-0.42 MiB, plus the caught-and-explained GC
  interference from big temporary lists.
- **PY-04**: when objects, not sequences, dominate memory, `__slots__`
  measured 40-60% per-instance savings. Same frugality instinct, one level
  down.
- **PY-08**: Instagram ran efficiency as a measurement program, and memory
  frugality was where it paid. Lazy pipelines are how services survive
  growth without rewrites.

## Checks

1. You need the 3rd-largest value from 50 million rows. One pass, lazy?
   What is wrong with `sorted(rows)[::-1][2]`?
2. A generator backed by a database cursor must be iterated twice in your
   code. What happens the second time, and what are your two options?
3. Explain eq. @eq-pipeline-memory to a colleague using the three-list
   parse-filter-map example.
4. Case PY-19 measured the generator as *slower*. Why does that not change
   the decision rule for a 10 GB input?

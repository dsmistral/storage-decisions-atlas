---
title: "Choosing the runtime: newer CPython vs PyPy vs native extensions"
number: 4
objectives:
  - order the speed levers so the cheap ones get tried first
  - predict the ceiling of a native extension from one measured fraction
  - name the costs that make PyPy and C extensions awkward teammates
---

# Choosing the runtime: newer CPython vs PyPy vs native extensions

*Decision point:* **DP-PY-4**.

## Hook

Your data-munging service is too slow. It is pure computation: parse,
normalize, aggregate, repeat. The team splits into camps. One says "rewrite
the hot part in Rust." Another says "run it on PyPy." A third points out that
nobody has upgraded Python since 3.9. Everyone is arguing about the same
machine from different rungs of a ladder, and nobody has measured which rung
they are standing on.

The argument dissolves once you see these as a ladder of levers, cheapest
first.

## The ways

**Upgrade CPython** - same code, faster interpreter:

```bash
$ python3.9 app.py    # baseline
$ python3.12 app.py   # the specializing interpreter, for free
```

**Run PyPy instead** - swap the whole interpreter:

```bash
$ pypy3 app.py        # JIT-compiles hot loops to machine code
```

**Extend with Cython or C** - keep Python, move one hot function:

```cython
# hotloop.pyx
def aggregate(rows):
    cdef double total = 0.0
    cdef Py_ssize_t i, n = len(rows)
    for i in range(n):
        total += rows[i].weight
    return total
```

**Extend with Rust via PyO3** - same idea, memory-safe compiled core:

```rust
#[pyfunction]
fn aggregate(rows: Vec<f64>) -> f64 {
    rows.iter().sum()
}
```

**Tune the running interpreter** - the runtime is a knob, not a constant:

```python
import gc
gc.freeze()      # Instagram-style GC control (cases PY-01, PY-08)
```

**Leave Python where Python is the wrong material** - new tooling is
increasingly written in compiled languages (case PY-13).

## Why they differ

The ways differ in where the speed comes from and what they cost you.

**Newer CPython speeds up everything a little.** Version 3.11's specializing
adaptive interpreter watches which types actually flow through hot bytecodes
and replaces the generic instructions with specialized ones, alongside
inlined Python-to-Python calls and cheaper frames. Measured on the official
benchmark suite: 10-60% faster than 3.10, about 25% on average (case PY-03).
The cost is an upgrade and a test run, and the gain compounds with every
other optimization you will ever make.

**PyPy replaces interpretation with compilation.** A tracing JIT turns hot
loops into machine code. First-party measurement: the geometric mean across
PyPy's own benchmark suite puts PyPy3.12 with JIT at 3.3 times faster than
CPython ([PyPy Speed Center](https://speed.pypy.org/)). The costs are warmup
(the JIT has to see the loop first) and compatibility, and the compatibility
cost is the big one: the C API is CPython's contract, and PyPy can only
emulate it. PyPy's own performance page is blunt: a C extension module
recompiled for PyPy "takes a very large hit", and if the module exists only
for speed, "it makes no sense to use it with PyPy at the moment" ([PyPy
performance notes](https://www.pypy.org/performance.html)). The consequence
is surprising: PyPy loves plain, boring Python loops and dislikes clever
C-accelerated idioms. Their page even warns against "abuse of itertools",
because simple Python code is what lets the JIT work.

**Native extensions move one function to compiled speed** while the program
keeps its shape. The price lives at the boundary: every call must convert
Python objects into native data and back.

That boundary is why the extension lever has a hard ceiling you can compute
before writing any Rust. Suppose profiling shows the hot function is a
fraction $f$ of total runtime, and the native version runs that fraction $s$
times faster. The new total time is

$$ T' = T\left[(1-f) + \frac{f}{s}\right], \qquad S = \frac{1}{(1-f) + f/s}. $${#eq-native-speedup}

Work the equation: a 100x-faster native core buys only about 9.2x overall
when the hot part is 90% of runtime, and a mere 2x when it is half. The
walls stay in Python. Pydantic v2's real 5x (case PY-15) is this equation
with an unusually friendly shape: validation where $f$ is large and data
crosses the boundary once, not per element.

**Tuning the runtime changes interpreter behavior without code changes.**
Instagram's GC work (cases PY-01, PY-08) and the free-threaded build
(case PY-11) are both stories of the runtime as a knob, and of workarounds
that dissolved when the runtime evolved underneath them.

![The runtime ladder: five levers from cheapest to most expensive. Try them in order, and step down only when measurement says the current rung is not enough.](assets/fig-04-runtime-ladder.svg)

## Decision rule

Take the rungs top-down. Leave a rung only when measurement says it is not
enough:

1. **Upgrade the runtime version first.** Zero code changes, about 25%
   average from 3.11 alone (PY-03), compounding with everything else.
2. **Profile, then fix algorithms and data structures.** This is PY-02's
   lesson, and it is also PyPy's own first advice ("tune your algorithms
   first", [PyPy performance notes](https://www.pypy.org/performance.html)).
   No runtime rescues an $O(n^2)$ loop.
3. **Compute-bound, mostly plain Python, few speed-critical C extensions?**
   Try PyPy: 3.3x geometric mean on their suite, at the price of warmup and
   an extension audit.
4. **One measured hot function with a large $f$?** Extend natively
   (Cython/C or Rust via PyO3), but compute eq. @eq-native-speedup first.
   If $f$ is small, the ceiling is low: stop at rung 2.
5. **Re-evaluate old workarounds when the runtime evolves.** The GIL
   workaround ladder looked permanent until PY-11. And when speed is the
   product itself, expect the product to be rewritten in a compiled language
   (PY-13).

## From the field

- **PY-03**: 3.11's specializing interpreter measured 10-60% faster, about
  25% average, for zero code changes. The cheapest rung, and teams still
  skip it.
- **PY-02**: Dropbox profiled first and rewrote one hot function in
  optimized Python: algorithm and data structure, not a new runtime. Most of
  the win usually lives in a handful of functions.
- **PY-08**: Instagram ran efficiency as a named program over the runtime
  itself, GC tuning included. Tuning the interpreter is a legitimate rung,
  not a hack.
- **PY-15**: Pydantic v2 moved validation into a Rust core and measured 5x.
  The native-extension rung, with a boundary-friendly workload.
- **PY-13**: Pyre to Pyrefly: the new type checker runs at 1.8M lines/s,
  written in Rust. When speed is the product, the product eventually stops
  being Python.
- **PY-11**: free-threaded builds re-measured across 3.13 and 3.14:
  single-thread overhead shrank while thread scaling improved. Rung 5 in
  action: a whole workaround ladder dissolved.

## Checks

1. Profiling says your hot function is 60% of runtime. What overall speedup
   does a 50x-faster native rewrite deliver (eq. @eq-native-speedup)?
   Compare that with what rung 1 gives for free.
2. Your service leans on several C extension modules for speed. Why is PyPy
   a poor first move, and which first-party statement supports that?
3. Two services share code: one is 95% waiting on the network, one is 95%
   computing. Which rungs apply to each?
4. How does the specializing interpreter (3.11) differ from a full JIT
   (PyPy) in kind, and where do the two agree?

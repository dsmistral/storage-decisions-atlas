---
title: "Reporting failure: exceptions vs error codes vs std::expected"
number: 1
objectives:
  - predict where the cost of each failure-reporting mechanism lands: happy path, sad path, or concurrency
  - choose between exceptions, error codes, and std::expected from failure frequency and build constraints
  - reserve assert and abort for what they are for: bugs, not failures
---

# Reporting failure: exceptions, error codes, and `std::expected`

*Decision point:* **DP-CPP-1**.

## Hook

The folklore is simple: C++ exceptions are slow, so serious codebases turn
them off. Whole industries do exactly that. Game studios build with
`-fno-exceptions` as a matter of course and invent their own replacements
for the facilities that disappear with them (case CPP-13).

Then Thomas Neumann measured it, and the folklore fell apart in an
interesting way. On the happy path, exceptions are nearly free: code inside
a `try` block that never throws runs at essentially the speed of code with
no error checks at all. The disaster was somewhere else entirely. In 2022,
throwing exceptions *concurrently* collapsed on large machines: one global
mutex in the unwinder meant that at a 1 percent failure rate on 128 threads,
a workload went from 31 ms to 1,030 ms, a 33x slowdown that had nothing to
do with the code being timed (case CPP-17). Three years later the mutex was
gone and the same workload ran in 34 ms (case CPP-18).

So the real question is not "are exceptions slow?" It is: where does each
mechanism put its cost, and does your program spend its time there?

## The ways

**Exceptions** - the failure leaves the normal control flow; destructors run
on the way out (RAII unwinding):

```cpp
int safe_div(int a, int b) {
    if (b == 0)
        throw std::invalid_argument("divide by zero");
    return a / b;   // try-block code carries no check
}

try {
    r = safe_div(x, y);
} catch (const std::exception& e) {
    log(e.what());     // one handler can serve a whole call stack
}
```

**Error codes** - the failure travels in the return value; the caller checks:

```cpp
std::errc safe_div(int a, int b, int& out) {
    if (b == 0)
        return std::errc::invalid_argument;
    out = a / b;
    return std::errc(0);
}

if (auto err = safe_div(x, y, r); err != std::errc(0)) {
    log(error_code_message(err));   // every caller, every call
}
```

**`std::expected<T, E>`** (C++23) - a sum type: the result or the error, in
the return value, with the error named in the signature:

```cpp
std::expected<int, std::errc> safe_div(int a, int b) {
    if (b == 0)
        return std::unexpected(std::errc::invalid_argument);
    return a / b;
}

auto r = safe_div(x, y);
if (!r) {
    log(to_string(r.error()));   // check is mandatory, error is typed
}
```

**Library types** (`tl::expected`, Outcome) - the same shape as
`std::expected`, standardized early for codebases pinned to pre-23
compilers. Same trade-offs; different spellings.

**`assert` and `abort`** - not failure reporting at all. These are for
violated invariants, states that cannot happen, and when they happen the
program is wrong:

```cpp
int height(Node* n) {
    assert(n != nullptr);   // a bug, not a condition the user can trigger
    return n->h;
}
```

## Why they differ

The mechanisms differ in where they put the cost, and there are exactly
three places: on every call, on the failing calls, and on the machine as a
whole under concurrency.

**Error values charge every call.** With a code or an `expected`, the check
and the branch happen on the happy path, and the result often travels as a
"fat" value (value plus error plus a tag), which costs registers and stack
traffic and can block inlining and tail calls. For a workload of $N$ calls
with failure probability $p$, the two mechanisms price out as:

$$ T_{\text{values}}(N,p) = N\,(C_{call} + C_{check}) + p\,N\,C_{raise}, \qquad T_{\text{exc}}(N,p) = N\,C_{call} + p\,N\,C_{raise}. $${#eq-error-path-cost}

The exceptions row has no $C_{check}$ term: the compiler moves the entire
error path into cold, out-of-line sections, and the happy path runs as if
there were no error handling. This is the same trade-off shape we met in
the Python volume's error-handling chapter (@eq-error-expected-cost), but
with very different constants: a C++ throw is far more expensive than a
Python exception raise, because unwinding walks the stack by interpreting
DWARF tables, and it used to be serialized.

**The sad path used to be single-threaded.** The 2022 tables (case CPP-17)
show the shape. Same workload, same machine class, only the thread count
and failure rate change:

| threads | 1 | 4 | 16 | 64 | 128 |
| --- | --- | --- | --- | --- | --- |
| 0% failure | 29 ms | 26 ms | 29 ms | 29 ms | 31 ms |
| 0.1% failure | 29 ms | 29 ms | 30 ms | 31 ms | 105 ms |
| 1% failure | 29 ms | 31 ms | 58 ms | 280 ms | 1,030 ms |
| 10% failure | 36 ms | 129 ms | 731 ms | 2,703 ms | 6,425 ms |

The happy path is flat: exceptions cost nothing when nothing throws, even
at 128 threads. But the moment throws become non-rare, the unwinder's
global mutex (protecting the unwind tables from `dlopen` and shared
library changes) turns the sad path into a convoy: one exception unwinding
at a time, on a 128-core machine.

![Throwing under concurrency, before and after the unwinder fix. Same machine class, sqrt microbenchmark; y is milliseconds for the whole workload, log scale. Data from P2544R0 (2022) and the follow-up measurement (2024).](assets/fig-01-exception-scaling.svg)

**The fix was in the runtime, not the language.** glibc gained a lock-free
lookup for static unwind tables (`_dl_find_object`, Florian Weimer), and
libgcc gained a lock-free B-tree for dynamically registered frames. The
2024 re-measurement (case CPP-18) on the same machine class: 1 percent
failure at 128 threads is 34 ms (was 1,030), 10 percent is 65 ms (was
6,425). Two caveats remain from the same source: clang's own unwinder
still had a global lock at the time of writing, and throwing remains an
order of magnitude more expensive than returning, so a *high* failure rate
is still the wrong regime for exceptions.

**The happy path, measured the other way.** CedarDB ran the comparison in
isolation (case CPP-19): a recursive Fibonacci workload with a depth check
that throws, against the same function rewritten with `std::expected` and
against a Rust version returning `Result`. Exceptions: 7.7 ms.
`std::expected` with a message: 37 ms, about 5x. Rust `Result`: about 4x
slower than exceptions. `expected` reduced to a bare error code: still
about 2x slower. The authors' diagnosis matches @eq-error-path-cost: the
checks and the fat return values eat instruction cache, micro-op cache,
and branch-predictor resources that the exception version spends on real
work. The same writeup counts the readability side of the ledger:
CockroachDB (Go, explicit error returns) contains 24,570 `if err != nil`
lines, while CedarDB (C++, exceptions) contains 140 `catch (` lines.

**Build flags are part of the design space.** With `-fno-exceptions`, the
exceptions column of the decision table is not slow, it is unavailable,
and `throw` becomes `abort`. Games and consoles choose this for binary
size and predictable latency (case CPP-13), but the flag is an API
contract: every header your code ships now obliges its users to live
without exceptions too, so the replacement facilities (error codes,
custom RTTI) must be planned before the switch is flipped, not after.

## Decision rule

Ask two questions, in order.

**Is this a failure or a bug?** A bug (violated invariant, impossible
state) gets `assert` or `abort`. It should never wear an error code, which
invites callers to "handle" a broken program, and never a catch handler,
which invites the program to keep running with a corrupted model.

**How often does it fail, and where must the answer land?**

- **Rare, deep, context-rich** (a request fails 100 frames above the
  detection point, one handler at the top logs it): exceptions, when the
  build has them. The happy path is measured free, and the 2022
  concurrency disaster is fixed on current glibc/gcc; just do not use
  throws as control flow for events that happen more than about once per
  hundred calls.
- **Common and local** (parse a string, look up a cache, validate user
  input, anything the user can trigger at will): `std::expected` or an
  error code. Here $p$ is large, so the sad path runs constantly and the
  per-call check is the cheaper bargain. As a bonus, the error type is
  visible in the signature.
- **Exceptions disabled by build** (games, consoles, some embedded): error
  codes or `expected`, chosen up front (case CPP-13). The flag is an API
  obligation, so decide at the project's start, not per function.
- **Across a library boundary**: prefer the mechanism the surrounding
  codebase already uses. `std::expected` crosses a boundary without
  obligating the caller to unwind anything, which is why pre-C++23
  codebases adopted `tl::expected` for exactly this seam.

## From the field

- **CPP-17** (primary): P2544R0, the 2022 measurement. Happy path flat to
  128 threads at every failure rate; sad path collapsing from a 33x
  slowdown at 1 percent failure and 207x at 10 percent. The paper that
  turned "exceptions are slow" into a precise statement about *where* the
  cost sits.
- **CPP-18** (primary): the 2024 follow-up. Same benchmark after the glibc
  and libgcc fixes: the 128-thread sad path fell from 1,030 ms (1 percent)
  and 6,425 ms (10 percent) to 34 ms and 65 ms. Also names the remaining
  gaps: clang's unwinder lock and slower unwinding through JIT-generated
  code.
- **CPP-19** (primary): CedarDB's exceptions-vs-error-values benchmark and
  boilerplate census: 7.7 ms vs 37 ms vs a 4x-slower Rust `Result` on the
  same workload, and 140 `catch` lines vs 24,570 `if err != nil` in a
  comparable database codebase.
- **CPP-13** (primary): the games industry builds with exceptions and RTTI
  off and hand-rolls the replacements. The reminder that the decision is
  made once per codebase, by build flag, and shapes everything downstream.
- Cross-reference: the Python volume's error-handling chapter derives the
  same two-term cost model for Python exceptions, where the constants
  flip the answer: there, raising is cheap and the check is the tax;
  here, the check is nearly free to *write* but the raise is expensive
  and was, until 2024, globally serialized.

## Checks

1. A profiler shows your server spending 40 percent of its time in
   `std::expected` move constructors and error checks, with a measured
   0.2 percent request failure rate. Which row of @eq-error-path-cost is
   dominating, and which mechanism would the decision rule suggest?
2. The 2022 tables show 0.1 percent failures costing almost nothing at
   12 threads but 3x at 128 threads. What single runtime structure
   explains both numbers, and why did it not affect the 0 percent row?
3. Your game engine ships headers to a studio that builds with
   `-fno-exceptions`. Your new API returns `expected<T, E>`. Does it
   compile for them? What about the same API throwing instead?
4. A teammate proposes replacing every `assert` with `std::expected`
   returns "so callers can handle it." Give the two reasons from this
   chapter why that confuses categories.

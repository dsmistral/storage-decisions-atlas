successfully downloaded text file (SHA: fcc65ee252f1ea3b389506e1dd7362e512c238ff)successfully downloaded text file (SHA: 9a6cded83cbb3e6bcae3c7a8dc199c32ba4d38e8)successfully downloaded text file (SHA: 1be5235fd8bf8edc2fd86c3f7b31f7967fb82276)successfully downloaded text file (SHA: 8acbf527bddffc8a85e711d18cb077a89f7e6672)successfully downloaded text file (SHA: de94d51dbc3e08ebc9741cc6e6c783913c8df3da)successfully downloaded text file (SHA: 31bb0fbb75696f6112ddfcabc39440612b65c2ce)successfully downloaded text file (SHA: 2368914c7ee1265e503870c7b07a606ab23024fc)# Python cases

## PY-01: Instagram disabled the cyclic garbage collector
- Source: [Dismissing Python Garbage Collection at Instagram](https://instagram-engineering.com/dismissing-python-garbage-collection-at-instagram-4dca40b29172) (primary); follow-up talk: [There and Back Again: Disable and re-enable garbage collector at Instagram, PyCon 2018](https://speakerdeck.com/pycon2018/zekun-li-there-and-back-again-disable-and-re-enable-garbage-collector-at-instagram) (primary)
- Context: Instagram ran one of the world's largest Django deployments, Python 2.7 at the time.
- Problem: The cyclic GC's gen-0 collections touched every object, which forced copy-on-write pages to be copied after fork, and GC pauses cost CPU.
- Change: They disabled the cyclic GC in production (deliberately leaking reference cycles) and pinned/leaked one object per GC-tracked class to stop copy-on-write page copying.
- Measured result: Double-digit percentage gains; roughly 10% of infrastructure cost saved (secondary write-up: [Arpit Bhayani](https://arpitbhayani.me/videos/disabling-python-garbage-collection-instagram/)).
- Transferable rule: In forked CPython servers, reference counting and GC behavior interact with copy-on-write memory; GC tuning is an infrastructure cost lever, not just a latency lever.
- When not to apply: Later Instagram work re-enabled the GC (see the PyCon 2018 follow-up); long-running processes with many cycles will leak unboundedly without it.

## PY-02: Dropbox's Python optimization anecdote
- Source: [A Python Optimization Anecdote](https://dropbox.tech/application/a-python-optimization-anecdote) (primary)
- Context: Dropbox's client infrastructure.
- Problem: A tool was too slow in pure Python.
- Change: Profile first, then a targeted rewrite of the single hot function in optimized Python (data-structure and algorithm changes) rather than a wholesale rewrite.
- Measured result: Large speedup from a small, localized change; exact figures in the post.
- Transferable rule: Profile before optimizing; in Python the win usually lives in a handful of hot functions, not across the codebase.

## PY-03: CPython 3.11 specializing interpreter
- Source: [What's New in Python 3.11](https://github.com/python/cpython/blob/main/Doc/whatsnew/3.11.rst) (primary); background: [The Specializing Interpreter in CPython 3.11+](https://www.kherashanu.com/blogs/2020-specializing-interpreter-cpython-311) (secondary), [Microsoft for Python Developers Blog](https://devblogs.microsoft.com/python/python-311-faster-cpython-team/) (primary)
- Context: The CPython interpreter itself (a large C program) was optimized by the Faster CPython team.
- Problem: CPython's generic bytecode interpretation was slow across common operations (attribute loads, binary ops, calls).
- Change: A specializing adaptive interpreter (quickening): hot bytecodes get replaced with specialized forms that assume the common type/layout, plus inlined Python-to-Python calls, cheaper frames, and a new exception design.
- Measured result: 10-60% faster than 3.10 on the pyperformance suite, average ~25% (per the official whatsnew).
- Transferable rule: Upgrading the runtime can be the cheapest large speedup available: zero code change, and it compounds with your own optimizations.

## PY-04: `__slots__` for per-instance memory
- Source: [Python __slots__: cut instance memory by 40-60% without changing your logic](https://dev-flow.io/en/posts/python-slots-memory-optimization/) (secondary)
- Context: General technique, relevant whenever millions of small objects are alive at once.
- Problem: Every plain-class instance carries a `__dict__`, which dominates memory for small objects.
- Change: Declare `__slots__` so instances use fixed slots instead of a dict.
- Measured result: Roughly 40-60% per-instance memory reduction reported.
- Transferable rule: When object count is the memory driver, kill per-object dictionaries before reaching for C extensions.
- When not to apply: `__slots__` breaks dynamic attributes and interacts with multiple inheritance; measure your real object population first.

## PY-05: Type checking 4 million lines at Dropbox
- Source: [Our journey to type checking 4 million lines of Python](https://dropbox.tech/application/our-journey-to-type-checking-4-million-lines-of-python) (primary)
- Context: Dropbox's monolithic Python codebase.
- Problem: A large untyped Python codebase is hard to refactor safely; bugs surface at runtime.
- Change: Gradual adoption of mypy, module by module, with migration tooling and enforced conventions.
- Measured result: 4M lines type-checked; the post documents the adoption path and bug classes caught.
- Transferable rule: For improvement beyond speed, gradual typing is the proven way to make huge Python codebases safely changeable.

## PY-06: A fork, copy-on-write, and a bug
- Source: [A War Story About a Python, a Fork, a Cow, and a Bug](https://blog.codingconfessions.com/p/a-war-story-involving-a-python-a) (secondary)
- Context: A production Python service using multiprocessing with fork.
- Problem: Subtle interactions between CPython reference counting, copy-on-write pages, and long-lived data made memory usage balloon and debugging extremely hard.
- Change: Understanding the interpreter's object model and reworking the shared-data strategy.
- Measured result: See post; the value is the diagnostic method as much as the fix.
- Transferable rule: Efficiency work in Python often means understanding the interpreter's object model (refcounts, GC, freelists), because runtime internals decide your memory behavior.

## PY-07: Instagram's move to Python 3
- Source: [Python3 posts, Instagram Engineering](https://instagram-engineering.com/tagged/python3) (primary); write-up: [Instagram Makes a Smooth Move to Python 3, The New Stack](https://thenewstack.io/instagram-makes-smooth-move-python-3/) (secondary)
- Context: Instagram's entire production Django codebase on Python 2.7 (same estate as PY-01).
- Problem: Stuck on a dead runtime; every future interpreter improvement (including PY-03's 10-60%) unreachable.
- Change: A deliberate migration program with tooling and a compatibility strategy, completed to 100% production coverage.
- Measured result: Full production migration completed; the Instagram series documents the method.
- Transferable rule: A runtime migration at huge scale is feasible when you build tooling and make the old/new boundary explicit; it unlocks all later runtime wins.

## PY-08: Web Service Efficiency at Instagram with Python
- Source: [Web Service Efficiency at Instagram with Python](https://instagram-engineering.com/web-service-efficiency-at-instagram-with-python-4976d078e366) (primary)
- Context: Instagram's Django monolith.
- Problem: Efficiency (CPU and memory) at Instagram scale.
- Change: A named efficiency program: profiling-driven projects over the runtime, GC, and service code rather than one-off fixes.
- Measured result: See post for the program and its reported gains.
- Transferable rule: Treat efficiency as an ongoing program with named projects and measurements, not a list of tricks.

## PY-09: asyncio rewrite for IO-bound work
- Source: [I Rewrote Our Crawler with asyncio and Got a 15x Performance Boost](https://dev.to/_eb7f2a654e97a60ae9f96e/i-rewrote-our-crawler-with-asyncio-and-got-a-15x-performance-boost-199j) (secondary)
- Context: An IO-bound crawler/scraper workload in Python.
- Problem: Thread-based blocking IO wasted most wall-clock time waiting.
- Change: Rewrote the IO layer on asyncio (concurrent non-blocking IO instead of thread pools).
- Measured result: ~15x throughput improvement reported for this workload class.
- Transferable rule: For IO-bound Python, the concurrency model (async vs threads vs processes) is a bigger lever than code micro-optimization; match the model to the bottleneck.

## PY-10: py-spy on a production FastAPI service
- Source: [Profiling FastAPI with Py-Spy: Finding the Bottleneck That's Costing You Seconds](https://uradical.io/latest-news/profiling-fastapi-with-py-spy-finding-the-bottleneck-that-s-costing-you-seconds) (secondary)
- Context: A production Python web service with unexplained latency.
- Problem: Latency that request logs could not explain; the slow code was not where the team assumed.
- Change: Attached py-spy (sampling profiler, no code changes) to the live process and read the flame graph.
- Measured result: The actual hot path was identified from seconds-level latency down to its source; see the post.
- Transferable rule: A sampling profiler that attaches to a running process (py-spy) is the lowest-friction entry point to measure-first debugging in Python (fills DG-06's Python slot with a worked example).

## PY-11: Free-threaded Python 3.13: the GIL becomes optional
- Source: [State of Python 3.13 Performance: Free-Threading, CodSpeed](https://codspeed.io/blog/state-of-python-3-13-performance-free-threading) (primary); official: [What's New in Python 3.13](https://github.com/python/cpython/blob/main/Doc/whatsnew/3.13.rst) (primary)
- Context: CPython shipping an experimental free-threaded build (PEP 703), removing the GIL.
- Problem: The GIL capped CPU-bound multithreading; the workaround ladder (multiprocessing, native extensions) has its own costs (cf. PY-06).
- Change: A no-GIL build with per-object locks; the community benchmarked single-thread overhead and multi-thread scaling across releases.
- Measured result: The free-threaded build's single-thread overhead shrank substantially across 3.13/3.14 builds while multi-threaded scaling improved (figures in the CodSpeed post and CPython release notes).
- Transferable rule: Runtime evolution can dissolve an entire class of workarounds: re-evaluate your concurrency model (threads vs processes vs asyncio, PY-09) when the runtime changes under you.

## PY-12: Building a production Python profiler: Datadog's engineering posts
- Source: [How we wrote a Python profiler, Datadog Engineering](https://www.datadoghq.com/blog/engineering/how-we-wrote-a-python-profiler/) (primary); [How we built an async-aware Python profiler](https://www.datadoghq.com/blog/engineering/async-python-profiler/) (primary); product context: [Continuous Profiler](https://www.datadoghq.com/blog/datadog-continuous-profiler/) (primary)
- Context: Continuous profiling in production at scale, fleet-wide.
- Problem: cProfile-style instrumentation distorts the program and cannot run always-on; async Python (coroutines, GIL interactions) breaks naive profilers.
- Change: Build a stack-based sampling profiler, then extend it to be async-aware (attributing time across event loops correctly).
- Measured result: Method-level: the posts document the design decisions and why sampling wins for always-on production profiling.
- Transferable rule: The mature form of DG-06's "measure first" is continuous profiling: an always-on, low-overhead sampler that attributes cost to code lines in production, including async code. This closes the corpus's Python-profiling-at-scale gap from the tool-builder's side.

## PY-13: Meta rebuilt its Python type checker for IDE-speed checking (Pyre → Pyrefly)
- Source: [Introducing Pyrefly, Meta Engineering](https://engineering.fb.com/2025/05/15/developer-tools/introducing-pyrefly-a-new-type-checker-and-ide-experience-for-python/) (primary)
- Context: Instagram's massive typed Python codebase; Pyre was born 2017 for it; Pyrefly is the Rust rewrite, open-sourced 2025.
- Problem: Type checks ran late (CI time); the checker was not fast or incremental enough to drive a responsive IDE, so type feedback arrived after the code was written.
- Change: Rebuilt the checker in Rust as Pyrefly: incremental, IDE-first (CLI and IDE share one view), with type inference for unannotated code.
- Measured result: "On large codebases we can check 1.8 million lines of code per second" (from the announcement).
- Transferable rule: Types only pay continuously when the checker is fast enough to run at keystroke time; checker speed is what turns annotations from a gate into a tool (the end of DP-PY-12's strictness ladder).
- When not to apply: Small codebases where stock mypy round-trips are already instant; this is a monorepo-scale answer.

## PY-14: The state of Python typing, measured across the community
- Source: [Typed Python in 2024: Well adopted, yet usability challenges persist, Meta Engineering (with JetBrains and Microsoft)](https://engineering.fb.com/2024/12/09/developer-tools/typed-python-2024-survey-meta/) (primary)
- Context: Joint JetBrains/Meta/Microsoft survey ten years after PEP 484; over 1,000 respondents; the authors note typing enthusiasts are likely overrepresented.
- Problem: Is gradual typing actually adopted, which tools win, and what blocks deeper adoption?
- Change: N/A (measurement, not a change): usage, tooling, and sentiment captured directly.
- Measured result: 88% "always" or "often" use types; mypy is the most used checker (67%) ahead of Pyright (38%, 24% use both); 62% use Pydantic and 14% *only* Pydantic, i.e., types reaching runtime use; drivers are better IDE support (59%), preventing bugs (49.8%), and documentation (49.2%); adoption is high even without CI enforcement (29.6% of those without type checking in CI still use types often/always); top friction: checker latency (mypy slow, 22 freeform mentions) and cross-checker inconsistency (21).
- Transferable rule: The gradual-typing ladder of DP-PY-12 is how the ecosystem actually behaves - hints win through IDE feedback and bug prevention, not enforcement; checker speed (see PY-13) is a first-order adoption factor, not a nicety.
- When not to apply: A self-selected survey is sentiment and usage data, not a controlled experiment; treat percentages as community shape, not truth about any one codebase.

## PY-15: Pydantic v2: validation rewritten in Rust, 5x faster for the same schemas
- Source: [Obtain a 5x speedup for free by upgrading to Pydantic v2, The Data Quarry](https://thedataquarry.com/blog/why-pydantic-v2-matters/) (secondary, with reproducible benchmarks; Pydantic's own announcement of the Rust core is primary)
- Context: Pydantic is the boundary-validation layer of much of the Python data ecosystem: over 100 million downloads a month, used by 20 of the 25 largest NASDAQ companies (per the post).
- Problem: Runtime validation in pure Python is slow, and slow validation pushes teams to skip validating at boundaries - the exact failure mode DP-PY-3 warns about.
- Change: Pydantic v2 moved the validation core to Rust (pydantic-core, via PyO3) with a largely compatible API.
- Measured result: The post's headline measurement is a 5x speedup from upgrading, from the rewritten core; Pydantic's own materials claim larger factors on some workloads (see the post's benchmark section).
- Transferable rule: The boundary-validation decision of DP-PY-3 (pydantic at the edge, slotted/plain records inside) gets cheaper when the validation core is fast; but the rule itself is unchanged - pay validation cost once where data enters, never per instance in a hot loop (the 62% Pydantic adoption in PY-14 shows where the ecosystem stands).
- When not to apply: Teams already on v1 code that rarely validates should not upgrade just for speed; the API has breaking changes and the win matters at validation-heavy scale.

## PY-16: High-throughput logging: filter placement beats library choice
- Source: [How to Optimize Python Logging for High-Throughput Applications: Processor Chain Performance](https://docs.bswen.com/blog/2026-04-29-python-logging-high-throughput/) (secondary)
- Context: A scraping pipeline processing about 1 million URLs per day; CPU spiked during peak hours.
- Problem: Profiling showed logging consuming significant CPU. Switching libraries (loguru, structlog, picologging) barely moved it, even though structlog benchmarked about 2x faster.
- Change: Kept structlog and reordered the work instead: filtering-bound loggers so disabled levels return before the processor chain runs; sampling (1% of successes, all failures) and deduplication moved before JSON serialization.
- Measured result: Library choice accounted for about 5% improvement; processor-chain reordering about 60%.
- Transferable rule: Where you filter matters more than which library you use: drop events before any formatting or serialization work, and sample high-volume successes while keeping every failure.
- When not to apply: Low-volume services can log everything; chain reordering only pays at high throughput.

## PY-17: EAFP vs LBYL: the measured crossover
- Source: [When it is easier to ask for forgiveness than permission?](https://twolodzko.github.io/posts/eafp-vs-lbyl.html) (secondary)
- Context: Microbenchmarks of the two error-handling styles on a division that fails with ZeroDivisionError.
- Problem: Folklore says exceptions are slow, or that they are free; neither claim is tested.
- Change: timeit comparisons on three setups: the pure success path, the pure failure path, and an error-rate sweep from 1 to 100,000 errors per million calls.
- Measured result: Success path: EAFP 88.4 ns vs LBYL 99.6 ns per call. All-failure path: EAFP 313 ns vs LBYL 87.1 ns (about 3.6x). Sweep over 1M calls: 100% error rate EAFP ~35 ms vs LBYL ~14 ms; 10% EAFP ~17 ms; at or below 1% EAFP drops below 15 ms, converging with LBYL's flat ~14 ms.
- Transferable rule: EAFP is free on the happy path and expensive per failure; the crossover is an error-rate question. Exceptions must be exceptional: common failures are branches, not exceptions.
- When not to apply: Microbenchmark of one operation shape; readability and contract concerns (custom hierarchies) can outweigh nanoseconds.

## PY-18: The release that failed eight times and said nothing
- Source: [Silent Failure #27: The Release That Failed Eight Times and Said Nothing](https://dev.to/dafili/silent-failure-27-the-release-that-failed-eight-times-and-said-nothing-2k3a) (secondary)
- Context: A Python service's gather fleet: slot release inside a `finally` block, guarded by `except Exception: pass`.
- Problem: `release_gather_slot` lost eight compare-and-swap attempts and returned the same `None` as success. With `LEASE_TTL = 3600.0`, one lost race made a corpus answer "busy" for an hour a day, with clean logs. A first fix (a WARN at the call site) did not fire because nothing on that path raises; the full 3848-test suite was green because no test touched the release code.
- Change: `release_gather_slot` returns a `bool` (False when the CAS loop lost all eight rounds); WARN lines name the slot, corpus, and TTL lapse; one release helper replaces three bare call sites; six new tests written against the unpatched tree failed first, then passed.
- Measured result: The bug produced a daily hour-long busy window per lost race; after the fix the failure is visible in one log line naming the resource. The touched test files went from 6 failed (unpatched tree) to 90 passed.
- Transferable rule: Failure paths must be distinguishable from success paths: return values that differ, plus a log line that names the resource. "A bool is better than None, but a bool gets dropped at the call site just as easily... The log line is the thing that survives."
- When not to apply: The author's own caveat: measured on one gather fleet and one 3600-second TTL; the pattern may be narrower than it seems.

## PY-19: List comprehension vs generator expression: size and speed measured
- Source: [List Comprehension vs Generator Expression](https://www.oscaralsing.com/list-comprehension-vs-generator-expression/) (secondary)
- Context: A 10,000-element range, measured with timeit (10,000 runs) and sys.getsizeof.
- Problem: Both constructs produce the same values; folklore disagrees on which to prefer.
- Change: Summed via list comprehension and via generator expression, then compared the object sizes.
- Measured result: Sum speed: listcomp 2.749/2.913/2.742 s vs genexp 4.163/4.152/4.161 s. Size: listcomp 87,624 bytes vs genexp 88 bytes.
- Transferable rule: List comprehensions are the fast path; generator expressions buy a ~1000x smaller footprint at a speed surcharge. The choice is a memory-model decision, not a style one.
- When not to apply: At small n the speed gap is noise; choose whichever reads better.

## PY-20: Proving generator laziness line by line, with a GC twist
- Source: [Python Memory Usage](https://blog.abraham-v.com/post/2018/003-python-memory-usage/) (secondary)
- Context: memory_profiler (line-by-line) comparison of sum over a generator expression vs a list comprehension, at limits 10,000 and 100,000.
- Problem: The memory claim for generator expressions is usually asserted, not proven.
- Change: Ran the same computation both ways under memory_profiler and read the per-line increments.
- Measured result: Generator line: 0.0 MiB increment at both limits. List line: 0.3867 MiB at 10,000; 0.4219 MiB at 100,000. At the larger limit the temporary list kept triggering garbage collection, visible as memory returned at unrelated lines.
- Transferable rule: Big temporary lists cost twice: once as footprint, once as GC cycles. Line-level profilers can catch that; generator pipelines remove it.
- When not to apply: memory_profiler's absolute numbers vary by allocator; trust the relative shape, not the exact MiB.

## PY-21: The queue that drained 2,500x slower: list.pop(0)
- Source: [This One Line Made My Python Queue 2,500x Slower (list.pop(0))](https://dev.to/refactorly/this-one-line-made-my-python-queue-2500x-slower-listpop0-54cj) (secondary)
- Context: A task queue of one million items drained with `list.pop(0)`.
- Problem: `pop(0)` on a list shifts every remaining pointer left, so draining n items costs about n^2/2 moves; the code looks innocent and is fine at small n.
- Change: One-line switch to `collections.deque` and `popleft()`. The post also measures `insert(0, x)`, `out = out + [x]` vs `append`, and the `str +=` single-reference trap.
- Measured result: Draining: 10,000 items 0.004 s vs 0.0002 s; 100,000 items 0.548 s vs 0.0018 s; 1,000,000 items 57.96 s vs 0.023 s (~2,500x). `insert(0, x)` 1.377 s vs `appendleft` 0.002 s (100,000 items). `out = out + [x]` 1.988 s vs append 0.0007 s (50,000 items). `str +=`: 0.008 s as a plain local vs 0.665 s with a second reference, 0.658 s on an attribute (300,000 iterations).
- Transferable rule: Choose the container from the dominant operation: ends-of-queue work wants deque, membership wants set/dict, precedence wants heapq, bulk numerics want unboxed storage. Warning sign in any profile: 10x more data, ~100x slower means a quadratic is hiding in a container operation.
- When not to apply: At small n the constant factors can favor the list; measure before rewriting working code.

## PY-22: The vanishing exception: a return inside finally
- Source: [A Python contextmanager gotcha](https://anarc.at/blog/2021-11-04-contextmanager-gotcha/) (primary, first-person debugging session with runnable code and output)
- Context: A `@contextmanager` generator whose `finally` clause ends in a `return`.
- Problem: An exception raised inside the `with` block was silently discarded: the caller continued past the raise, no traceback anywhere. The mechanism is not exotic: the Python language reference (section 8.4, The try statement) states "If the finally clause executes a return, break or continue statement, the saved exception is discarded." A truthy `__exit__` return does the same via the with statement's documented suppression.
- Change: Remove the `return` from the `finally`; cleanup decides resources, never the function's control flow.
- Measured result: Demonstrated on Python 3.9.2 (Debian 11): the `with bad()` block prints "exception not raised!" and execution continues; the corrected manager re-raises as expected.
- Transferable rule: An in-flight exception survives a cleanup region only if the finally runs no return/break/continue and `__exit__` returns falsy. Keep both switches off unless suppression is the documented purpose.
- When not to apply: Deliberate suppression exists (contextlib.suppress with a named type); the rule is about accidental control flow in cleanup.

## PY-23: Agentic property-based testing finds real bugs in top Python packages
- Source: [Finding bugs with Claude and property-based testing](https://www.anthropic.com/research/property-based-testing) (primary; NeurIPS 2025 Deep Learning for Code workshop paper, data public)
- Context: An agent reads type annotations, docstrings, and comments of popular Python packages, proposes invariants, and writes property-based Hypothesis tests that search for counterexamples.
- Problem: Example-based tests only verify inputs the developer imagined; bugs cluster in unimagined edge cases.
- Change: Property-based testing at scale: the agent ran against a curated set of over 100 popular packages (NumPy, SciPy, Pandas, requests, and more), collected and ranked bug reports, and validated them with three expert human reviewers (about one hour of review per bug) before filing.
- Measured result: 984 candidate bug reports; manual review of 50 found 56% valid, 32% valid-and-reportable; rubric ranking raised top-scored reports to 86% valid, 81% valid-and-reportable. Example find: numpy.random.wald sometimes returned negative samples (Wald samples must be positive), traced to catastrophic cancellation, fixed with a merged patch. Several bugs already patched by maintainers.
- Transferable rule: Property-based testing searches the input domain via stated invariants, the bug class example tests structurally cannot reach; and any bug-finding pipeline needs a validation step before it becomes noise.
- When not to apply: Finding a property is the hard part; for code without clean invariants, plain example tests plus fixtures remain the workhorse.

successfully downloaded text file (SHA: 7ce7566dd477b6b1100a210176722fa7e17c5647)successfully downloaded text file (SHA: 8946c1869b69852ba8f409a6f80a688bf19a9576)successfully downloaded text file (SHA: f57979ee1d50dab7e37e171862f479b97fb638fc)successfully downloaded text file (SHA: 7341330ab5f6bef3a1296772bf966bc9a07e218b)# C++ cases

## CPP-01: Chromium: let the compiler do the work
- Source: [Chromium Blog: Faster Chrome - Let The Compiler do the work](https://blog.chromium.org/2021/12/faster-chrome-let-the-compiler-do-the-work.html) (primary)
- Context: Chrome browser, enormous C++ codebase, performance across all platforms.
- Problem: Hand-optimizing a codebase of Chrome's size does not scale.
- Change: Build-time optimizations: Profile-Guided Optimization (PGO), Full LTO / ThinLTO, and section ordering, wired into the official build.
- Measured result: Gains to startup and runtime across platforms from compiler-level work alone (exact figures in the post).
- Transferable rule: Turning on PGO/LTO is often the highest-leverage, lowest-risk C++ performance work available, because it uses real-world profiles rather than guesses.

## CPP-02: BOLT on Chromium
- Source: [Optimizing Chromium with BOLT](https://aaupov.github.io/blog/2022/11/12/bolt-chromium) (secondary, by a BOLT/LLVM author)
- Context: Post-link binary optimizer (BOLT) applied to the Chromium browser.
- Problem: Even with LTO, instruction/data layout in the final binary leaves i-cache and branch-predictor performance on the table.
- Change: Sample a profile (perf/LBR), reorder functions and basic blocks at post-link time with BOLT.
- Measured result: Measurable speedups on top of existing optimizations; figures in the post.
- Transferable rule: Post-link layout optimization is additive to PGO/LTO and touches no source code; a cheap experiment for any large C++ binary.

## CPP-03: Meta's F14 hash tables
- Source: [Open-sourcing F14 for memory-efficient hash tables](https://engineering.fb.com/2019/04/25/developer-tools/f14/) (primary); docs: [folly/container/F14.md](https://github.com/facebook/folly/blob/main/folly/container/F14.md) (primary)
- Context: Facebook's production C++ services; `std::unordered_map` is memory-hungry at scale.
- Problem: Memory footprint and cache behavior of the standard hash containers.
- Change: F14: 14-way SIMD-probed open-addressing hash tables in folly, with a familiar API.
- Measured result: Significant memory savings and faster lookups versus std::unordered_map in production use (figures in the post).
- Transferable rule: In server C++, container choice is a memory *and* cache-performance decision; well-engineered alternatives to std containers exist with measurable wins.

## CPP-04: Swiss Tables
- Source: [Swiss Tables Design Notes](https://abseil.io/about/design/swisstables) (primary)
- Context: Google's design notes for the hash table behind `absl::flat_hash_map`.
- Problem: Chained hash tables waste memory and destroy cache locality.
- Change: Open addressing with SIMD parallel probing over a control-word metadata array.
- Measured result: Large memory and speed improvements over std::unordered_map (design notes include the reasoning and benchmarks).
- Transferable rule: Same lesson as F14 from a second independent implementation: hash container design is a first-order performance decision.

## CPP-05: High Performance Networking in Chrome
- Source: [The Performance of Open Source Software: High Performance Networking in Chrome](https://aosabook.org/en/posa/high-performance-networking-in-chrome.html) (primary)
- Context: Chrome's network stack chapter in POSA.
- Problem: The web's latency is dominated by connection setup, queueing, and transport behavior.
- Change: A stack of design decisions: connection reuse, the move from pipelining to multiplexing, prioritization, preconnect, and how the stack schedules requests.
- Measured result: The chapter explains each mechanism's measured motivation (for example, why multiplexing beat pipelining).
- Transferable rule: For networked apps, the biggest wins come from protocol and architecture (fewer round trips, prioritization), not micro-optimizations; read this to see how a stack reasons about latency budgets.

## CPP-06: Data-oriented design (Mike Acton, CppCon 2014)
- Source: [CppCon 2014: Data-Oriented Design and C++, Mike Acton](https://isocpp.org/blog/2015/01/cppcon-2014-data-oriented-design-and-c-mike-acton) (primary talk)
- Context: Insomniac Games; console/game software where every cycle counts.
- Problem: OOP-style abstractions (pointer-chasing, virtual dispatch, scattered allocations) destroy cache locality; cache misses dominate runtime.
- Change: Organize code around data transformations and memory layout (arrays of hot data, batch processing), not object hierarchies.
- Measured result: Talk-level doctrine backed by concrete hardware numbers (cache-miss costs) in the slides.
- Transferable rule: In performance-critical C++, memory layout and access patterns beat class design; reason in cache misses, not operations.

## CPP-07: Chrome on Android: Freeze Dried Tabs
- Source: [Chromium Blog: Speeding up Chrome on Android Startup with Freeze Dried Tabs](https://blog.chromium.org/2022/09/speeding-up-chrome-on-android-startup.html) (primary)
- Context: Chrome for Android startup path.
- Problem: Restoring tabs required heavy deserialization and bootstrap work on the startup critical path.
- Change: Pre-serialize tab state ("freeze dry") and rebuild the UI first from a lightweight representation, deferring the rest.
- Measured result: Faster startup on Android; figures in the post.
- Transferable rule: Startup optimization usually means removing work from the critical path (defer, pre-serialize, presume), not making the remaining work faster.

## CPP-08: jemalloc at Facebook
- Source: [Scalable memory allocation using jemalloc, Engineering at Meta](https://engineering.fb.com/2011/01/03/core-infra/scalable-memory-allocation-using-jemalloc/) (primary)
- Context: Facebook's production C/C++ (and other) services.
- Problem: The system allocator's fragmentation and scaling limits wasted large amounts of memory and CPU under multithreaded load.
- Change: Adopt jemalloc across the fleet and contribute fixes back.
- Measured result: Meaningful memory-footprint reductions in production; figures in the post.
- Transferable rule: Swapping the allocator is one of the cheapest whole-program performance/memory interventions in C/C++; it needs no code changes and its wins are fleet-wide.

## CPP-09: mimalloc: allocator design as a research problem
- Source: [mimalloc: A new, high-performance, scalable memory allocator for the modern era, Microsoft Research](https://www.microsoft.com/en-us/research/blog/mimalloc-a-high-performance-scalable-memory-allocator-for-the-modern-era/) (primary)
- Context: Microsoft Research's redesign of malloc from first principles.
- Problem: Existing allocators compromise between free-list simplicity and thread contention.
- Change: Free-list sharding per page, bounded deterministic structures, and techniques that keep the fast path allocation-light.
- Measured result: Outperforms leading allocators across benchmark suites (figures and technical report MSR-TR-2019-18 linked from the post).
- Transferable rule: Allocator choice is a measured decision with real headroom; when allocation is hot, test mimalloc/jemalloc/tcmalloc against your baseline rather than assuming the default is fine.

## CPP-10: SIMD intrinsics in practice
- Source: [Improving performance with SIMD intrinsics in three use cases, Stack Overflow Blog](https://stackoverflow.blog/2020/07/08/improving-performance-with-simd-intrinsics-in-three-use-cases/) (primary); case study: [Multicore versus SIMD instructions: the "fasta" case study, Daniel Lemire](https://lemire.me/blog/2018/01/02/multicore-versus-simd-instructions-the-fasta-case-study/) (primary)
- Context: Data-parallel kernels: parsing, filtering, and sequence analysis.
- Problem: Scalar loops process one element per instruction while the hardware can operate on wide vectors.
- Change: Rewrite hot kernels with SIMD intrinsics (SSE/AVX) or let the compiler auto-vectorize with data laid out for it.
- Measured result: Multi-x speedups on the selected kernels (figures in the posts); Lemire's case study shows SIMD can beat adding cores for the same workload.
- Transferable rule: Before buying more cores, check whether the hot kernel is data-parallel: a SIMD rewrite (or vectorization-friendly data layout, cf. DG-08) can outperform horizontal scaling for the same cost.

## CPP-11: Optimizing auto-vectorized code
- Source: [A case in optimizing auto-vectorized code, Oliora blog](https://oliora.github.io/2023/08/07/Optimizing-auto-vectorized-code.html) (primary)
- Context: A single hot function in C++ where the compiler's auto-vectorizer was defeated by code shape.
- Problem: Small source-level details (aliasing, data layout, branch structure) silently prevent vectorization, leaving large speedups unclaimed.
- Change: Restructure the function so the compiler can vectorize: restrict aliasing assumptions, adjust loops and layouts, verify with vectorizer reports.
- Measured result: Substantial speedup of the function from source-level changes alone (figures in the post).
- Transferable rule: Auto-vectorization is a contract between data layout and code shape; read the vectorizer's report before writing intrinsics (pairs with CPP-10 and DG-08).

## CPP-12: A game optimization harness before optimizations
- Source: [Game Optimization Methodology, or How 3 Days of Building a Test Harness Gave Me More FPS Than a Month of Writing Code](https://dev.to/illarn/game-optimization-methodology-or-how-3-days-of-building-a-test-harness-gave-me-more-fps-than-a-4j1l) (secondary)
- Context: Game development (frame-time budgets), a common blind spot for optimization effort.
- Problem: A month of scattered optimization produced less improvement than expected, because changes were made without a stable measurement setup.
- Change: Build a repeatable frame-time test harness first (fixed scenarios, deterministic inputs, per-system timings), then optimize against it.
- Measured result: Three days of harness work yielded more FPS improvement than the prior month of unplanned optimizing (per the write-up).
- Transferable rule: In frame-budget software, the measurement harness is the optimization; without deterministic scenarios, every "improvement" is anecdote (instantiate DG-11 for games).

## CPP-13: Life without RTTI: game-dev alternatives to dynamic_cast
- Source: [Is there life without RTTI, or How we wrote our own dynamic_cast, PVS-Studio](https://pvs-studio.com/en/blog/posts/cpp/0998/) (primary)
- Context: Game-industry practice: many studios build with exceptions and RTTI disabled.
- Problem: RTTI and exceptions add binary size and runtime overhead, and are banned in many codebases and consoles; yet code still needs safe downcasts.
- Change: Implement a custom RTTI/type-id scheme and a replacement for `dynamic_cast` that fits the engine's data model.
- Measured result: The article walks the implementation and its trade-offs; the practice is standard across the games industry.
- Transferable rule: Compiler feature flags (exceptions/RTTI off) are a real performance/binary-size lever in C++, but they create API obligations: plan the replacement facilities (error codes, custom RTTI) before flipping the switch.

## CPP-14: Riot Games: profiling methodology for game systems
- Source: [Profiling: Measurement and Analysis, Riot Games Technology](https://technology.riotgames.com/news/profiling-measurement-and-analysis) (primary); [Profiling: Optimisation, Riot Games Technology](https://technology.riotgames.com/news/profiling-optimisation) (primary); related: [Improving Performance by Streamlining League's Server Selection](https://www.riotgames.com/en/news/tech-blog-cpu-usage) (primary)
- Context: Riot Games (League of Legends), the named-studio frame-time case this corpus lacked.
- Problem: Player-facing latency and CPU budgets on game clients and servers.
- Change: A two-part methodology: build measurement and analysis pipelines first (in-game profilers, telemetry), then run optimization passes against them; a worked example trims server-selection CPU usage.
- Measured result: The series reports the measured CPU and latency improvements from targeted fixes (figures in the posts).
- Transferable rule: The studio-grade version of CPP-12/DG-11: measurement infrastructure is a product system with owners, not a script; optimization passes are scheduled against its numbers.

## CPP-15: Epic Games: optimizing Unreal Engine for Fortnite Battle Royale
- Source: [How Epic Games optimized Unreal Engine for Fortnite Battle Royale, Part 1 (analysis of Epic's optimization work)](https://medium.com/@rgbguy/how-epic-games-optimized-unreal-engine-for-fortnite-battle-royale-part-1-8190f10bf940) (secondary)
- Context: Fortnite Battle Royale running Unreal Engine on everything from high-end PCs to mobile/Switch.
- Problem: A battle-royale scene with 100 players, huge draw distances, and constant streaming exceeds frame budgets on low-end hardware.
- Change: A stack of engine-level optimizations: aggressive level-of-detail and culling, scalable settings tiers, reduced effect complexity, and renderer work prioritized for the 30/60fps targets.
- Measured result: The series compiles the techniques behind Fortnite's playable performance across the hardware matrix (figures in the source series).
- Transferable rule: Ship across a hardware matrix by making quality scalable and measuring per tier, rather than optimizing one golden configuration (the studio-scale version of WEB-19's device-aware thinking).

## CPP-16: string_view's dangling-view bug class, and the analyzer that catches it
- Source: [Detecting lifetime errors of std::string_view objects in C++, Kovacs, Horvath, Porkolab (arXiv 2408.09325)](https://arxiv.org/abs/2408.09325) (primary paper)
- Context: std::string_view since C++17: cheap, popular, and unmanaged - its lifetime is tied to the viewed string only by convention. (The paper's related-work section recites the memory-safety baseline: ~70% of Microsoft's and of Chrome's fixed security vulnerabilities were memory safety issues.)
- Problem: Views dangle when the underlying string is destroyed, cleared, reassigned, or reallocated; returning a view to a local, calling methods on a stale view, and passing dangling views into library calls are easy, silent mistakes.
- Change: A Clang Static Analyzer checker (cplusplus.StringViewChecker) that models string buffers and views symbolically, marks views released on invalidation, and warns when a released view is used (returns, method calls, function arguments); built on the existing cplusplus.InnerPointer module, which had already found use-after-free errors in GPGME, Facebook's RocksDB, and LLDB.
- Measured result: The paper's evaluation of the checker is in the source; per-project numbers are not excerpted here (see the paper's evaluation section).
- Transferable rule: Non-owning views buy speed with a lifetime obligation; DP-CPP-4's rule (string_view for read-only parameters) is safe only with tooling or discipline that enforces the obligation at boundaries.
- When not to apply: If the codebase cannot run static analysis in CI, prefer owning parameters (const std::string&, std::string by value/move) so the type system carries the lifetime.

## CPP-17: P2544R0: the unwinder mutex, measured
- Source: [P2544R0: C++ exceptions are becoming more and more problematic, Thomas Neumann (TUM), WG21](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2022/p2544r0.html) (primary paper, experiments published)
- Context: WG21 proposal, Feb 2022; gcc 11.2, clang 13, and MSVC measured on AMD Ryzen 9 5900X and dual-socket EPYC 7713 (128 cores, 256 execution contexts).
- Problem: Folk wisdom says exceptions are slow, and database systems had started avoiding them on rumor; nobody had isolated where the cost actually lands.
- Change: Microbenchmarks separating the happy path (no throw) from the sad path (throw at controlled failure rates), single-threaded and concurrent, plus root-cause analysis of the table-driven unwinder.
- Measured result: Happy path: try-block code that never throws runs at the speed of code with no error checks (fib scenario, 12 threads: 14 ms vs a 12 ms no-check baseline). Sad path, single-threaded: graceful (10% failures: 23 ms vs 19 ms on the sqrt workload). Sad path, concurrent: the unwinder's global mutex serializes all failures; at 128 threads, 1% failures cost 1,030 ms vs 31 ms baseline (33x), 10% failures 6,425 ms (207x).
- Transferable rule: The cost of exceptions is not on the happy path; it is on the sad path under concurrency. A global lock in a runtime failure path serializes every core's failures.
- When not to apply: measured with Itanium-ABI table-driven unwinding; other implementations (Windows SEH) differ in detail.

## CPP-18: Three years later: the unwinder fix, measured
- Source: [C++ exception performance three years later, Database Architects (Thomas Neumann)](http://databasearchitects.blogspot.com/2024/12/c-exception-performance-three-years.html) (primary)
- Context: Follow-up to CPP-17, December 2024; gcc 14.2 on the same dual-socket EPYC 7713.
- Problem: The 2022 unwinder contention was real but could not be fixed inside the language without breaking ABI; would it ever be fixed?
- Change: Two runtime fixes outside the language: glibc's _dl_find_object (Florian Weimer) makes static unwind-table lookup lock-free, and libgcc gains a lock-free B-tree for dynamically registered frames (Neumann's patch series, relevant to JIT-generated code).
- Measured result: sqrt workload, 128 threads: 1% failure 34 ms (was 1,030 ms), 10% failure 65 ms (was 6,425 ms). Remaining gaps named in the same post: clang's own unwinder still had a global lock (DwarfFDECache) at the time of writing, and unwinding through JIT-generated code remains slower.
- Transferable rule: Re-measure old slow verdicts: a runtime fix can flip a folk conclusion without any change in your project's code.

## CPP-19: CedarDB: exceptions vs error values, like for like
- Source: [Why I Prefer Exceptions to Error Values, CedarDB (Philipp Fent)](https://cedardb.com/blog/exceptions_vs_errors/) (primary, benchmark shown in the post)
- Context: A C++ database team comparing exceptions, std::expected, and (for reference) Rust's Result on the same recursive workload with a depth-check failure; server-side perspective where any failure must be handled, not crash the process.
- Problem: Error values are assumed cheap and exceptions assumed expensive; on the happy path the assumption may be backwards, and the boilerplate cost of explicit checks is rarely counted.
- Change: One Fibonacci workload implemented as: throwing version, std::expected with a message, std::expected with a bare error code, plus a Rust Result version; plus a boilerplate census of two comparable database codebases.
- Measured result: 10k iterations, n=15: exceptions 7.7 ms; std::expected with message 37 ms (about 5x); Rust Result about 4x slower than exceptions; bare error code still about 2x slower. Census: CockroachDB (Go, explicit errors) 24,570 'if err != nil' lines vs CedarDB (C++, exceptions) 140 'catch (' lines.
- Transferable rule: Error-value checks are not free: they consume instruction cache, micro-op cache, and branch-predictor resources and block inlining and tail calls. Choose error values for frequent, expected failures, not as a default because exceptions are assumed slow.
- When not to apply: single-threaded code, high failure rates, or exceptions-disabled builds change the constants; measure your own regime.

## CPP-20: The allocator frame benchmark: new, malloc, calloc, pmr, arena
- Source: [ZII and Arena Allocators in C++: Zero Is Initialization, Benchmarked, Pavel Guzenfeld](https://pavelguzenfeld.com/posts/cpp-zii-arena-allocator/) (primary measurement, reproduced on Compiler Explorer)
- Context: One frame of a scratch arena: 1,000 32-byte Detection structs allocated, two fields written, all released; GCC 14.4 at -O2 -std=c++23, an i7-12700H pinned to one core, nanobench, median of three runs.
- Problem: Per-object new/delete pays the general-purpose allocator's costs (lock, search, metadata) plus a destructor call per object, even when the whole group shares one lifetime.
- Change: Same frame measured five ways: new/delete, malloc/free, calloc/free, hand-rolled arena_push/arena_reset (with and without zeroing), and the standard pmr::monotonic_buffer_resource over a fixed buffer.
- Measured result: per object: malloc/free 7.7 ns, new/delete 9.8 ns, calloc/free 9.2 ns, arena 0.8 ns (9.6x vs malloc), zeroed arena 0.9 ns (zeroing costs about 0.13 ns), pmr::monotonic_buffer_resource 2.0 ns (3.8x vs malloc, 2.5x slower than the hand-rolled arena). On Compiler Explorer's shared machines the arena led by about 4x; the ordering held. Caveats noted by the author: single thread, one size class, warm per-thread cache, the best case for malloc; none of the worse cases help malloc.
- Transferable rule: Measure the allocator against the workload's lifetime shape: group lifetimes make the bump allocator about an order of magnitude cheaper per object; the standard library resource is a portable middle point.
- When not to apply: mixed sizes, multiple threads, and fragmented heaps are harder for malloc than for the arena, but individual-free workloads still require the general allocator or a pool.
## CPP-21: shared_ptr measured: atomic refcount traffic per copy, double allocation, and the cycle leak
- Source: [shared_ptr is an anti-pattern, Dmitry Danilov](https://ddanilov.me/shared-ptr-is-evil/) (primary measurement, code and program output in the post; also presented at Core C++ 2022)
- Context: Micro-benchmarks and observable-output experiments on std::shared_ptr internals: reference-counter traffic when passing by value vs by const reference, heap allocation counts when constructing via the constructor vs std::make_shared, reference cycles, and the make_shared + weak_ptr interaction.
- Problem: shared ownership looks free at the call site; in reality every copy is an atomic increment and every destruction an atomic decrement on the shared control block, construction via the constructor performs two heap allocations per object, and mutual shared_ptr members leak because the count never reaches zero.
- Change: none by itself - this is the measurement behind the ownership idiom: pass by const reference, construct with make_shared, break cycles with weak_ptr, and prefer sole ownership.
- Measured result: passing a shared_ptr<int> by value 999,999 times took 3,616 microseconds vs 2 microseconds passing by const reference - the atomic increment/decrement pair per call. Constructing 100,000 shared_ptr<size_t> in a vector: 200,003 allocations and 4,873,728 bytes via the constructor vs 100,003 allocations and 4,073,728 bytes via make_shared (valgrind memcheck heap summaries). The A<=>B shared_ptr cycle's destructors never run; replacing one side with weak_ptr fixes it. And make_shared + weak_ptr has its own caveat: because object and control block share one allocation, the object's memory persists until all weak owners die (cppreference: the memory occupied by T persists until all weak owners are destroyed), demonstrated by reading the object through a raw pointer after use_count hit 0.
- Transferable rule: shared ownership is a measurable per-copy cost (atomic reference-count traffic) and a design cost (a shared_ptr makes the heap object effectively a global variable, per Sean Parent); default to automatic storage or unique_ptr, pass shared_ptr by const reference, construct with make_shared, and co-own only when the lifetime is genuinely shared.
- When not to apply: genuinely shared lifetimes - a cache whose producers are not the only owner of the data, or asynchronous frameworks in the Boost.Asio style, where ownership really is shared and shared_ptr is the honest design.

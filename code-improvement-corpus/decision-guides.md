# Decision guides: which way and when

Cross-cutting material: how to choose between the options the cases present.

## DG-01: Optimize vs rewrite
Pattern across cases: rewrites are justified by *structural* limits, never by "the code is slow".
- RS-01 (Discord): rewrite justified because the GC's pause profile could not meet latency requirements at any tuning.
- RS-04 (Pingora): rewrite justified because NGINX's connection model, not its speed, was the ceiling.
- PY-02 (Dropbox): a *localized* optimization beat any rewrite; the hot spot was a handful of functions.
- WEB-09 (Pinterest): a front-end rebuild justified by an architecture that could not meet a performance budget.
Rule-of-thumb ladder: profile, then algorithm/data structure, then allocation/runtime behavior, then localized rewrite of the hot spot, then systemic rewrite. Move down a step only when the previous step is exhausted *and measured*.

## DG-02: The allocation/GC improvement ladder
Cases: PY-01, JV-01, JV-02, JV-03, RS-01.
1. Reduce the allocation rate first (Twitter doctrine: most JVM tuning wins come from not creating garbage).
2. Change object layout/lifetime (Instagram: pin/leak classes to protect copy-on-write; PY-04 `__slots__`).
3. Then tune or change the collector (Netflix: ZGC for pause-bound services).
4. Only then consider a no-GC language (Discord).
Cost of intervention rises with each step; most teams should stop at steps 1-2.

## DG-03: The memory safety ladder
Cases: C-01, C-02, C-03, C-04, C-05, RS-05, RS-06.
- Measurement first: classify your own CVEs (curl: ~50% C mistakes; Microsoft: ~70% memory safety; Android: 76% to 24% after Rust adoption).
- For existing C/C++: fuzzing, static analysis, branch-coverage testing, bounds-check discipline (SQLite, curl).
- For new code: prefer memory-safe languages; Android shows the fleet-level effect.
- Incremental safe rewrite (module by module, like ROFL) beats big-bang rewrites in risk-adjusted terms.
- Budget note: one Heartbleed-class bug (C-04) costs more than years of hardening process.

## DG-04: Compiler-level wins without touching code
Cases: PY-03, CPP-01, CPP-02.
- Upgrading the runtime (CPython 3.11+: ~25% average) is often the cheapest large win in dynamic languages.
- PGO/LTO and post-link layout (BOLT) buy measurable speed in large C/C++ binaries with zero source risk.
- Order of operations: get compiler/runtime wins *before* hand-optimizing, because they change what is worth hand-optimizing.

## DG-05: Architecture beats code
Case: [Prime Video reduces costs by 90% by moving from serverless microservices to a monolith](https://www.infoq.com/news/2023/05/prime-ec2-ecs-saves-costs/) (primary).
- A distributed architecture paid per-invocation costs for a high-volume, single-purpose pipeline; consolidating into a monolith on EC2/ECS cut infrastructure cost ~90%.
- Lesson: "improvement" includes architecture and deployment topology; the most expensive inefficiencies are often per-unit costs multiplied by call volume, invisible to code profilers.
- Corollary from CPP-05: in networked systems, round trips and protocol design dominate; count round trips before counting instructions.

## DG-06: Measure first: the toolchain per language
The single recurring method in every case above.
- Python: cProfile/py-spy for hot spots, tracemalloc for memory, pyperformance for runtime upgrades (PY-02, PY-03).
- C/C++: perf and flame graphs, BOLT profiles, sanitizers (ASan/UBSan), fuzzers (libFuzzer/OSS-Fuzz) (C-02, CPP-02).
- JS/WASM: `--trace-deopt` / `--trace-opt`, DevTools performance panel, Lighthouse plus field CWV data (JS-01, WEB-01).
- Java: async-profiler, GC logs, JFR (JV-04, JV-01).
- Rust: perf and flame graphs, allocation counters, heap profilers (RS-02).
- Web: Core Web Vitals field data as the source of truth; lab tools only for debugging (WEB-01, WEB-02, WEB-04).
Rule: every optimization claim in this corpus comes with a number produced by one of these tools. A proposed improvement without a before/after number is a hypothesis, not a case.

## DG-07: The strangler fig pattern for migrations
- Source: [StranglerFigApplication, Martin Fowler](https://martinfowler.com/bliki/StranglerFigApplication.html) (primary); [Embracing the Strangler Fig pattern for legacy modernization, Thoughtworks](https://www.thoughtworks.com/en-us/insights/articles/embracing-strangler-fig-pattern-legacy-modernization-part-one) (primary)
- The pattern behind RS-05, RS-06, RS-07, JS-04, JS-05, PY-07: interpose a facade in front of the old system, migrate capability by capability behind it, then delete the old code.
- Transferable rule: Migrations succeed as capability-by-capability strangling with an interposition layer; a big-bang rewrite is the riskiest option on every axis (schedule, correctness, rollback).

## DG-08: Data layout beats object design
- Source cases: CPP-06, CPP-03, CPP-04, RS-02.
- Across game engines, server C++, and planet-scale caches, the recurring win is reorganizing data for cache locality and per-element overhead, not rewriting logic.
- Transferable rule: Before rewriting code, redesign the data. Ask: how big is one element, where does it live, and how many cache lines does the hot loop touch? (RS-02's 100 TB came from exactly this question.)

## DG-09: Profile-guided optimization as a repeatable program
- Source cases: CPP-01, CPP-02; [Profile-guided optimization: a case study, Canonical](https://canonical.com/blog/2024/11/18/profile-guided-optimization-a-case-study) (primary); [Automating efficiency of Go programs with Profile-Guided Optimizations, Uber](https://www.uber.com/us/en/blog/automating-efficiency-of-go-programs-with-pgo/) (primary)
- Beyond Chromium: Canonical measured PGO wins for Ubuntu packages, and Uber wired PGO into automated builds of Go microservices so every service gets compiler-level optimization from production profiles.
- Transferable rule: PGO is not a one-off experiment; once profile collection is automated, compiler-level optimization becomes a standing, fleet-wide efficiency program with near-zero code risk. The Go toolchain shipping first-class PGO support shows the pattern spreading beyond C++.

## DG-10: Why big-bang rewrites fail, and what replaces them
- Sources: [Why Big Rewrites Fail (and What Works Instead)](https://potapov.dev/blog/why-rewrites-fail/) (secondary); [Case Study: A Failure To Iterate Became A Full Rewrite](https://shermanonsoftware.com/2024/07/15/case-study-a-failure-to-iterate-became-a-full-rewrite/) (secondary); [Why Big-Bang Modernizations Fail: Real-World Case Studies and Lessons](https://www.ringstonetech.com/post/why-big-bang-modernizations-do-not-succeed-case-studies) (secondary); contrast with DG-07's primary sources.
- The recurring failure mode: a rewrite is proposed as a clean-slate fix, freezes feature work, chases a moving target, and stalls before parity.
- The working alternatives in this corpus are all incremental: strangler fig (DG-07), module-by-module safe-language ports (RS-06, RS-07), codemod-driven migrations (JS-05), and runtime/toolchain upgrades (PY-03, PY-07).
- Transferable rule: A rewrite is justified only by a structural limit (DG-01) and should be shaped as a sequence of shipped increments with a rollback path; if no incremental path exists, that is usually a sign the real problem is architecture, not the language.

## DG-11: Continuous performance tracking as a project institution
- Source cases: [rustc-perf, the Rust compiler performance tracker](https://github.com/rust-lang/rustc-perf) (primary); [live data](https://perf.rust-lang.org/) (primary); [Exploring the Rust compiler benchmark suite, Kobzol](https://kobzol.github.io/rust/rustc/2023/08/18/rustc-benchmark-suite.html) (secondary); [Performance testing, rustc dev guide](https://rustc-dev-guide.rust-lang.org/tests/perf.html) (primary); [Rust compiler performance survey 2025, Rust Blog](https://blog.rust-lang.org/2025/06/16/rust-compiler-performance-survey-2025/) (primary)
- The Rust compiler runs a public benchmark suite (real-world crates) against every proposed change; regressions show up before merge, and the data is public. The 2025 survey shows performance is tracked as a community-level priority.
- This generalizes the corpus's method: PY-03 (pyperformance guiding CPython), CPP-01 (PGO from real profiles), JV-04 (continuous profilers), WEB-01 (A/B measurement) are all versions of "no change ships without a performance number".
- Transferable rule: Exhaustive improvement requires infrastructure: a fixed benchmark suite, an always-on runner, and a rule that regressions block merges. Without it, optimizations decay; with it, improvement compounds.

## DG-12: Database index war stories: the cheapest and most dangerous fix
- Sources: [A single missing database index took our app from 120ms to 4.8s](https://www.iamabhishek.com/blog/a-single-missing-database-index-took-our-app-from-120ms-to-4-8s) (secondary); [We added the "missing" PostgreSQL index. The query got 31x faster. Production got slower.](https://medium.com/engineering-playbook/data-science-isnt-what-you-think-26eb7df61484) (secondary); [The Index That Made Queries Slower: A Postgres Performance Postmortem](https://medium.com/@amb39305/the-index-that-made-queries-slower-a-postgres-performance-postmortem-f5d7543d8a56) (secondary)
- Two sides of the same lever: a missing index took an app from 120 ms to 4.8 s per request; adding the "obvious" index made one query 31x faster while slowing production overall (extra write cost, bad plan choices).
- Transferable rule: Indexes are read-write trade-offs, not free wins: measure the query plan before and after, and account for write amplification. The fix that looks free is often shifting cost to the write path (ties to DG-05's "count what is multiplied by volume").

## DG-13: Go vs Rust: the decision data
- Source cases: RS-01 (Discord), RS-13 (InfluxDB); counterpoint: [Why Rewriting Go in Rust Was Not the Best Idea](https://techpreneurr.medium.com/why-rewriting-go-in-rust-was-not-the-best-idea-58d696890a2b) (secondary); analysis: [Why Every Go Storage System Ends Up Fighting Go](https://muratkarslioglu.com/blog/why-not-go-for-storage/) (secondary); migration guide: [Migrating from Go to Rust, corrode](https://corrode.dev/learn/migration-guides/go-to-rust/) (primary)
- Pattern: teams leave Go when they need memory control at scale (GC spikes under load, per-entry overhead); teams regret the rewrite when their bottleneck was actually architecture or when they needed Go's iteration speed and GC was fine.
- Transferable rule: The Go-to-Rust decision hinges on one measurable question: is your latency/memory ceiling caused by the GC or by your design? Instrument the GC first (RS-01's evidence); rewrite only if the GC profile is the binding constraint, and go in strangler increments (DG-07).

## DG-14: Caching is not free: Redis war stories
- Sources: [Redis Saved Us. Then Redis Killed Us. Here's What Changed.](https://medium.com/@guvencanguven965/redis-saved-us-then-redis-killed-us-heres-what-changed-6296bd4c64f9) (secondary); [Redis Made Things Slower. Here's Why.](https://medium.com/lets-code-future/redis-made-things-slower-heres-why-05e118d5b121) (secondary)
- Two recurring failure modes: caches that outlive their assumptions (hot keys, serialization overhead, network round trips that exceed the work saved), and caches that become architectural single points of failure (stampedes when they fail).
- Transferable rule: A cache is a bet: serialize + network round trip versus recompute. Measure both sides (hit-rate value and added failure modes) before and after; if the work you are caching is cheaper than the round trip, the cache is the bottleneck (ties to DG-05's per-call-cost lens and DG-12's write-path trade-offs).

## DG-15: Caching at scale done right: Meta's memcached and TAO
- Source cases: [Scaling memcached at Facebook, Engineering at Meta](https://engineering.fb.com/2008/12/12/core-infra/scaling-memcached-at-facebook/) (primary); [Cache made consistent, Engineering at Meta](https://engineering.fb.com/2022/06/08/core-infra/cache-made-consistent/) (primary)
- The first-party counterpart to DG-14's war stories: Meta built memcached into a fleet-wide system (region pools, replication, leases to prevent stampedes), then TAO with explicit consistency guarantees for the social graph (async refills, version-based invalidation).
- Transferable rule: At scale, caching design is about *invalidation and failure behavior*, not hit rate: decide what happens on miss (lease? refill? stale-read bound?) before optimizing the hit path. The 2022 post shows the same program still iterating 14 years later, which is what "caching as architecture" looks like.

## DG-16: GC pressure in Go: the ballast era
- Source case: [Go memory ballast: How I learnt to stop worrying and love the heap, Twitch](https://blog.twitch.tv/en/2019/04/10/go-memory-ballast-how-i-learnt-to-stop-worrying-and-love-the-heap/) (primary)
- Context: Twitch's chat servers, before the Go GC's later improvements.
- Problem: Small heaps made the Go GC run constantly; GC CPU usage dominated the service despite modest live-data size.
- Change: Allocate a large "ballast" (a huge backing slice) to inflate the heap-size target so the GC cycles rarely; later replaced by GOGC tuning and runtime improvements.
- Measured result: GC CPU usage fell by roughly two-thirds (exact figures in the post).
- Transferable rule: GC pressure is a function of the GC's target heuristics interacting with your live-set size; before rewriting in Rust (DG-13), measure the GC's CPU share and try the allocation-side levers. The ballast hack is also the clearest evidence for why Go later grew a soft-memory-limit option.

## DG-17: Query planner war stories: when the database guesses wrong
- Sources: [One Word That Fixed a 126-Second Query (SQLite ANALYZE), Atomic Object](https://spin.atomicobject.com/sqlite-query-planner-cross-join-analyze/) (primary); [A Deep Dive Into Unexpectedly Slow SQLite Queries, Isaac Hodes](https://isaachodes.io/p/a-deep-dive-into-unexpectedly-slow-sqlite-queries/) (secondary); [How I made a 31M-row SQLite query go from 168 seconds to 5 seconds](https://dev.to/tianninglab/how-i-made-a-31m-row-sqlite-query-go-from-168-seconds-to-5-seconds-h6m) (secondary)
- Three independent stories with the same shape: correct schema, correct index, terrible plan. The fixes were running ANALYZE (fresh statistics), understanding the planner's cross-join/plan choices, and restructuring the query/indices for a 31M-row table (168 s to 5 s).
- Transferable rule: In SQL, the plan is the program: before touching code or hardware, read EXPLAIN/EXPLAIN QUERY PLAN, refresh statistics, and check whether the planner is using your index at all (extends DG-12: indexes are necessary but not sufficient).

## DG-18: SQLite in production: know the concurrency model before you scale
- Sources: [What 200 Concurrent Users Taught Me About SQLite Performance](https://dev.to/eugenioenko/what-200-concurrent-users-taught-me-about-sqlite-performance-442j) (secondary); [SQLite WAL Mode for Better Concurrent Web Performance](https://dev.to/ahmet_gedik778845/sqlite-wal-mode-for-better-concurrent-web-performance-4fck) (secondary); context: [SQLite documentation on WAL](https://www.sqlite.org/wal.html) (primary)
- The recurring lesson: SQLite is not "a small Postgres". Its single-writer model, lock behavior in the default journal mode, and busy-handling decide production behavior under concurrent load. WAL mode, sane busy timeouts, and connection discipline change outcomes dramatically; expectations set by client/server databases cause the failures.
- Transferable rule: Match the database to the workload's concurrency shape first (many readers + one writer works well in WAL; heavy multi-writer needs a server DB), and enable the mode that fits before blaming the engine (extends DG-12/DG-17: the planner and the indexes matter only after the right architecture).

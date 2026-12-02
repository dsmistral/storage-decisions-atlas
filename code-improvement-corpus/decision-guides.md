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

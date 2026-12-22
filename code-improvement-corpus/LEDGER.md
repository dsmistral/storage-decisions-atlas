successfully downloaded text file (SHA: b0b340adbfddb4db0beed6d331f36c27763ff5cf)successfully downloaded text file (SHA: 378301fdf68ba657d2af60c4df7484a40d3ff279)successfully downloaded text file (SHA: 9cd34388e58510c51f0d41d20b1071dddccf0bc2)successfully downloaded text file (SHA: 96a80f403321af1a1da504886de8bba50b7d0b37)successfully downloaded text file (SHA: 2bf0a0f38df749f5afdc714f162c51ebfed8a629)successfully downloaded text file (SHA: 00afc3bbd740f6cda736c7fa04e7c57fcadf1837)successfully downloaded text file (SHA: 0352f2b214de666552b8efa278b69295c4cabbeb)successfully downloaded text file (SHA: 94bb473a30a7cd5cbd703243a1be8476a4d9c24c)successfully downloaded text file (SHA: b29b0054ed86c6293e567ffb7878125d79c8e4c3)successfully downloaded text file (SHA: d9736ef7347240f82420a8a542925b78de734944)successfully downloaded text file (SHA: 461633ce43393d60af2dc700ac8de7c119f733e5)successfully downloaded text file (SHA: f3bfb09d89ea311174b715e7af941a80e53687d7)successfully downloaded text file (SHA: b1adb6d631b2da81cb69bcfdea2a57c95637a122)successfully downloaded text file (SHA: 608d3486443d35e84cfa38fd002588e87cd7c49b)successfully downloaded text file (SHA: e7091cbe4afd99a218c7bbfaf0eccfd9197ee60e)successfully downloaded text file (SHA: 0ad2735891802d7fdbcee002ee1aa36692846bf2)successfully downloaded text file (SHA: 8141780201ef5fadc1cf699d3e0e8226aa92757d)successfully downloaded text file (SHA: 233d8aadbef24625dfa861617354370269f4ffe3)successfully downloaded text file (SHA: 3e6ab97346feff4f50eddffef0d8f41cf449cce8)# Case Ledger

| ID | Language | Category | One line | Source type |
| --- | --- | --- | --- | --- |
| PY-01 | Python | performance/memory | Instagram disabled the cyclic GC to stop page-copying overhead | primary |
| PY-02 | Python | performance | Dropbox profiled one hot function and rewrote it in optimized Python | primary |
| PY-03 | Python | performance | CPython 3.11 specializing interpreter: 10-60% faster with no code change | primary |
| PY-04 | Python | memory | `__slots__` cuts per-instance memory by roughly 40-60% | secondary |
| PY-05 | Python | reliability | Dropbox type-checked 4M lines of Python with mypy | primary |
| PY-06 | Python | correctness/performance | Fork + copy-on-write + reference counting war story | secondary |
| C-01 | C | security | Half of curl's CVEs were C memory-handling mistakes | primary |
| C-02 | C | security/process | curl's concrete practices for keeping C code safe at 180k lines | primary |
| C-03 | C | security/testing | SQLite "Defense Against the Dark Arts": 100% MC/DC branch test coverage | primary |
| C-04 | C | security/failure | Heartbleed: what a missing bounds check costs | primary |
| C-05 | C/C++ | security/data | ~70% of Microsoft's patched CVEs were memory safety issues | primary |
| CPP-01 | C++ | performance | Chromium: let the compiler do the work (PGO, LTO, ThinLTO) | primary |
| CPP-02 | C++ | performance | BOLT post-link layout optimization applied to Chromium | secondary |
| CPP-03 | C++ | memory/performance | Meta's F14 hash tables: memory-efficient replacement for std::unordered_map | primary |
| CPP-04 | C++ | memory/performance | Swiss Tables: SIMD-accelerated hash set design notes | primary |
| CPP-05 | C++ | architecture | High Performance Networking in Chrome (POSA chapter) | primary |
| JS-01 | JavaScript | performance | Writing JS the V8 optimizer can actually keep optimized | secondary |
| JS-02 | JavaScript | performance | Discord: native-level performance with React Native on iOS | primary |
| JS-03 | JavaScript | performance | List virtualization: rendering millions of rows without freezing the browser | secondary |
| WEB-01 | HTML/CSS | performance/business | Vodafone: 31% better LCP, 8% more sales | primary |
| WEB-02 | HTML/CSS | performance/business | Rakuten 24: Core Web Vitals work, +53.37% revenue per visitor | primary |
| WEB-03 | HTML/CSS | performance | Telegraph: fixing CLS caused by ads and embeds | primary |
| WEB-04 | HTML | performance/data | Browser-level `loading=lazy` on images | primary |
| WEB-05 | HTML/CSS | performance | Web font loading strategies measured in a case study | secondary |
| WEB-06 | CSS | performance | `content-visibility` cuts rendering work offscreen | primary |
| WEB-07 | Web/WASM | performance | Figma moved C++ to WebAssembly: 3x faster load | primary |
| WEB-08 | HTML/CSS | performance | Figma faster: loading, dragging, zooming up to 3x | primary |
| WEB-09 | Web/PWA | performance/business | Pinterest PWA rebuild: engagement and revenue gains | primary |
| JV-01 | Java | performance | Netflix on Generational ZGC: bending pause times | primary |
| JV-02 | Java | performance | Netflix adopts virtual threads: wins and pinning pitfalls | primary |
| JV-03 | Java | performance | Twitter's JVM performance tuning lessons | secondary |
| JV-04 | Java | method | async-profiler flame graphs: profiling finds embarrassing bottlenecks | secondary |
| RS-01 | Rust | performance/memory | Discord: Go to Rust for ReadStates, GC spikes eliminated | primary |
| RS-02 | Rust | memory | Cloudflare optimized the 1.1.1.1 DNS cache, saved ~100 TB of memory | primary |
| RS-03 | Rust | performance | Stylo: Rust made Firefox CSS styling parallel | primary |
| RS-04 | Rust | performance/reliability | Cloudflare Pingora: Rust proxy replacing NGINX at internet scale | primary |
| RS-05 | Rust | security/data | Android: memory safety vulnerabilities fell as Rust adoption grew | primary |
| RS-06 | Rust | security/migration | Cloudflare rewrote an NGINX module (ROFL) in Rust | primary |
| DG-01 | cross | decision | Optimize vs rewrite: when a rewrite pays | mixed |
| DG-02 | cross | decision | The allocation/GC improvement ladder (Instagram, Netflix, Twitter) | mixed |
| DG-03 | cross | decision | Memory safety ladder: harden C vs adopt safe languages | mixed |
| DG-04 | cross | decision | Compiler-level wins you get without touching code | mixed |
| DG-05 | cross | decision | Architecture: Prime Video serverless-to-monolith ~90% cost cut | primary |
| DG-06 | cross | method | Measure first: the profiler toolchain per language | mixed |

| PY-07 | Python | migration | Instagram migrated fully to Python 3 with tooling | primary |
| PY-08 | Python | method | Instagram ran efficiency as a named measurement-driven program | primary |
| PY-09 | Python | performance | asyncio rewrite for IO-bound crawler, ~15x | secondary |
| C-06 | C | security/process | OSS-Fuzz: continuous fuzzing found thousands of bugs | primary |
| CPP-06 | C++ | performance | Data-oriented design: cache locality beats OOP (Acton, CppCon 2014) | primary talk |
| CPP-07 | C++ | performance | Freeze Dried Tabs: Chrome Android startup via pre-serialized state | primary |
| JS-04 | TypeScript | reliability | TypeScript adoption at Slack | primary |
| JS-05 | TypeScript | migration | Airbnb ts-migrate: codemod-driven TS migration at scale | primary |
| JS-06 | JavaScript | performance | JS bundle cut 1.83 MB to 165 KB, dependency-first | secondary |
| WEB-10 | HTML/CSS | performance/data | Image formats measured cross-browser (arXiv): WebP/AVIF savings | primary paper |
| WEB-11 | method | performance | Snapcraft: timing instrumentation solved Chromium snap startup | primary |
| JV-05 | Java | performance | Virtual threads after JDK 24: pinning limitation removed | primary |
| RS-07 | Rust | migration | Fish 4.0: incremental C++ to Rust port shipped | primary |
| RS-08 | Rust | security | Rust in Windows drivers | primary |
| RS-09 | Rust | security/migration | Rust out of experimental status in the Linux kernel | primary |
| DG-07 | cross | decision | Strangler fig: incremental migration behind a facade | primary |
| DG-08 | cross | decision | Data layout beats object design | mixed |

| WEB-12 | HTML/CSS | performance/business | Trendyol: INP -50%, +1% CTR | primary |
| WEB-13 | HTML/CSS | performance/business | QuintoAndar: INP -80%, +36% conversions | primary |
| WEB-14 | video/media | performance | Netflix per-title encode optimization | primary |
| WEB-15 | video/media | performance | Netflix dynamic optimizer / shot-based encodes | primary |
| JV-06 | Java | performance | LMAX Disruptor: single-thread hot path, mechanical sympathy | primary |
| C-07 | C | security/API | Linux kernel retires strlcpy for strscpy | primary |
| C-08 | C/C++ | security/mitigations | Chromium memory-safety program and mitigation data | primary |
| CPP-08 | C++ | memory | jemalloc adopted fleet-wide at Facebook | primary |
| CPP-09 | C++ | memory | mimalloc: allocator design as research (MSR) | primary |
| RS-10 | Rust | security/performance | AWS Firecracker: Rust microVMs behind Lambda | primary |
| RS-11 | Rust | memory | Meilisearch allocator swap investigation | primary |
| RS-12 | Rust | performance | Tokio scheduler 10x redesign | primary |
| JS-07 | JavaScript | performance | React Compiler: automatic memoization measured | primary/secondary |
| JS-08 | JavaScript | performance | Adaptive hydration (MRAH) measured in React | primary paper |
| DG-09 | cross | decision | PGO as a repeatable, automated program (Canonical, Uber) | mixed |

| WEB-16 | HTML/CSS | performance/business | Yahoo! JAPAN News: CLS fixes, +15% page views per session | primary |
| WEB-17 | HTML/CSS | performance/business | Yahoo! JAPAN News: bfcache, +9% mobile revenue | primary |
| JV-07 | Java | performance | G1 vs ZGC vs Shenandoah on 847 production pauses | secondary |
| C-09 | C/C++ | security/mitigations | MiraclePtr eliminates exploitable use-after-free in Chromium | primary |
| C-10 | C/C++ | security/tooling | AddressSanitizer: hundreds of hidden bugs found in large projects | primary paper |
| RS-13 | Rust | migration | InfluxDB 3 core rebuilt from Go on Rust + Arrow | primary |
| RS-14 | Rust | cost/sustainability | AWS: sustainability and cost effects of Rust | primary |
| JS-09 | JavaScript | performance | Signals/fine-grained reactivity vs VDOM, measured | primary paper |
| CPP-10 | C++ | performance | SIMD intrinsics: multi-x kernel speedups | primary |
| DG-10 | cross | decision | Why big-bang rewrites fail; incremental alternatives | secondary |

| WEB-18 | HTML/CSS | performance | Web-font layout shift measured and fixed (metric overrides) | primary |
| WEB-19 | HTML/CSS | performance | Next.js TTFB from ~800ms to <100ms | secondary |
| JS-10 | JavaScript | architecture | Shopify Hydrogen: high-performance storefront building blocks | primary |
| RS-15 | Rust | migration/embedded | Embedded Rust in production: practitioner reports | primary |
| CPP-11 | C++ | performance | Restructuring code so auto-vectorization engages | primary |
| DG-11 | cross | method | Continuous performance tracking (rustc-perf as the model) | primary |

| PY-10 | Python | method | py-spy attached to a live FastAPI service found the real hot path | secondary |
| C-11 | C | architecture | OpenSSL 3.0 provider refactor: swappable crypto modules | primary |
| WEB-20 | HTML/CSS | performance/data | AVIF 12-43% smaller than WebP on tested photos | secondary |
| JV-08 | Java | performance | Virtual threads two years in: war stories, JDK 25 fixes | secondary |
| CPP-12 | C++ | method | Game optimization harness: 3 days of setup beat a month of tweaks | secondary |
| DG-12 | cross | decision/database | Index war stories: 120ms to 4.8s missing; 31x faster but production slower | secondary |
| DG-13 | cross | decision | Go vs Rust: the GC-profile question and counterpoints | mixed |

| JS-11 | JavaScript | performance | Chrome's Speedometer 3.1 record: whole-stack campaign, public benchmarks | primary |
| JS-12 | JavaScript | adoption | SolidStart (signals) in production: experience report | secondary |
| CPP-13 | C++ | performance | Life without RTTI: custom dynamic_cast in game builds | primary |
| RS-16 | Rust | performance | Tuning async Rust/Tokio for production | secondary |
| DG-14 | cross | decision/caching | Caching is not free: Redis war stories | secondary |

| RS-17 | Rust | migration/embedded | Embassy HALs released with stable Rust support | primary |
| JV-09 | Java | performance | The original pauseless GC algorithm (Azul, VEE 2005) | primary paper |
| WEB-21 | network | performance | Cloudflare Speed Week: published network latency dashboards | primary |
| WEB-22 | video/media | performance/data | Meta's AV1 deployment white paper; YouTube codec analysis | primary |
| DG-15 | cross | decision/caching | Caching at scale done right: Meta memcached and TAO | primary |

| PY-11 | Python | performance | Free-threaded Python 3.13: the GIL becomes optional, measured | primary |
| C-12 | C | security/data | OpenSSL CVEs by version: measuring the refactored era | secondary |
| CPP-14 | C++ | method | Riot Games: profiling methodology for game systems | primary |
| WEB-23 | HTML/CSS | data | Web Almanac 2024/2025: performance distributions for the whole web | primary |
| WEB-24 | HTML/CSS | performance | Faster arXiv: first-party CDN rollout with measured downloads | primary |
| JV-10 | Java | performance | Generational ZGC on Amazon EMR HBase: tail latency | primary |

| WEB-25 | video/media | performance | Twitch: VP9 for high-motion esports streaming | primary |
| WEB-26 | HTML/CSS | data | Web Almanac 2025: page weight and fonts distributions | primary |
| DG-16 | cross | decision | GC pressure in Go: Twitch's memory ballast story | primary |
| DG-17 | cross | decision/database | Query planner war stories: ANALYZE and plan misreads | mixed |

| PY-12 | Python | method/tooling | Datadog's Python sampling profiler, then async-aware | primary |
| CPP-15 | C++ | performance | Epic's Fortnite optimization across a hardware matrix | secondary |
| WEB-27 | HTML/CSS | performance | WordPress-to-Astro rebuilds with before/after numbers | secondary |
| WEB-28 | HTML/CSS | architecture | Wikimedia's Thumbor migration for on-demand thumbnails | primary |
| DG-18 | cross | decision/database | SQLite in production: WAL and the concurrency model | mixed |

| PY-13 | Python | performance/reliability | Meta rebuilt its Python type checker in Rust (Pyre to Pyrefly), checking 1.8M lines/s for IDE-time feedback | primary |
| RS-18 | Rust | performance/tooling | Compile-time engineering: workspaces, feature pruning, hakari, faster linkers, with measured wins | secondary |
| CPP-16 | C++ | security/API | string_view dangling views: the bug class, and the Clang static analysis that catches it | primary paper |
| CPP-17 | C++ | performance | P2544R0: unwinder mutex measured; happy path flat, concurrent sad path collapses with core count | primary paper |
| CPP-18 | C++ | performance | 2024 follow-up: lock-free unwind lookup fixes the sad-path collapse (1,030/6,425 ms to 34/65 ms at 128 threads) | primary |
| CPP-19 | C++ | performance | CedarDB: exceptions vs std::expected vs Rust Result on one workload; happy path 5x for exceptions; boilerplate census 24,570 vs 140 | primary |
| RS-19 | Rust | performance/correctness | Iterator fusion verified at the assembly level; iterator composition has a semantic footgun (spawn/join) | secondary |
| WEB-29 | HTML/CSS | architecture | Container queries in an existing design system: bake-in broke flexbox layouts, opt-in convention won | primary |
| PY-14 | Python | reliability/data | Python typing measured across 1,000+ developers: 88% adoption, mypy 67%, Pydantic 62% | primary |
| RS-20 | Rust | memory/performance | Sentry SDK: the whole Rust string-type field compared on size_of, clone cost, SSO | primary |
| WEB-30 | HTML/CSS | accessibility/data | WebAIM survey: 67.7% of screen reader users navigate by headings first, landmarks rarely primary | primary |
| JS-13 | JavaScript | architecture/security | Cloudflare Workers added ES modules: globals to explicit bindings, Service Worker format kept | primary |
| JS-14 | JavaScript | performance | chalk 5 goes pure ESM: install size less than half of v4, zero dependencies | primary |
| JS-15 | JavaScript | performance | V8 fast-async campaign: await 3 microticks to 1, Promise.all 8x, await beats hand-written chains | primary |
| JS-16 | JavaScript | performance/concurrency | 8-hour migration: unbounded Promise.all crashed the DB; 10K ops 2 min/1.2 GB vs capped 8 min/200 MB vs batched 6 min/50 MB | secondary |
| JS-17 | JavaScript | performance/observability | async_hooks empty init hook: +69% doxbee, ~2x wikipedia, hapi -33% req/s | primary |
| WEB-31 | HTML/CSS | performance | Is CSS Grid really slower than Flexbox? Measured: engines disagree, deltas small | primary measurement |
| WEB-32 | HTML/CSS | performance/architecture | GitHub CSS-in-JS to CSS Modules: 55% less SSR time, 25% less component init | primary |
| WEB-33 | HTML/CSS | accessibility/data | 3.08% of Internet Archive visitors measured at a non-default root font size: the population px sizing excludes | secondary (quotes a primary study) |
| C-13 | C | memory | Arena vs malloc at 1M allocations: 10.44x alloc, ~358,000x bulk free | primary measurement |
| CPP-20 | C++ | memory | Allocator frame benchmark: arena 9.6x vs malloc, pmr 3.8x, zeroing ~free | primary measurement |
| CPP-21 | C++ | memory/performance | shared_ptr measured: atomic refcount traffic per copy (3,616us vs 2us per 1M), make_shared halves allocations, cycle leak + weak_ptr | primary |
| PY-15 | Python | performance | Pydantic v2's Rust core: 5x faster boundary validation for the same schemas | secondary |
| PY-16 | Python | performance | High-throughput logging: filter placement beat library choice, ~5% vs ~60% on a 1M-URL/day pipeline | secondary |
| PY-17 | Python | performance | EAFP vs LBYL measured crossover: EAFP wins the happy path, ~3.6x slower at 100% error rate, converges near 1% | secondary |
| PY-18 | Python | reliability | Silent release failure: same return as success, hour-long daily busy; fixed with bool + WARN naming the resource | secondary |
| PY-19 | Python | memory/performance | List comprehension vs generator expression at 10k elements: 87,624 vs 88 bytes; listcomp faster (2.75-2.91 vs 4.15-4.16 s) | secondary |
| PY-20 | Python | memory | memory_profiler line-by-line: generator 0.0 MiB vs listcomp 0.39-0.42 MiB; big temp lists trigger GC cycles | secondary |
| PY-21 | Python | performance | list.pop(0) queue drain 2,500x slower than deque.popleft() at 1M items; also insert(0), out=out+[x], and the str += single-reference trap measured | secondary |
| PY-22 | Python | reliability | A return inside a finally discards the in-flight exception (vanishing traceback in a @contextmanager); language rule, demonstrated on 3.9.2 | primary |
| PY-23 | Python | reliability | Agentic property-based testing: 984 bug reports across 100+ packages, 56-86% valid after review; numpy.random.wald negative samples fixed | primary |
| JV-11 | Java | migration | Netflix's Java evolution: Java 21 rollout with records + pattern matching, Spring Boot standardization | secondary |
| JV-12 | Java | performance | JEP 280 string concat under the hood: invokedynamic, its tuning history, measured startup wins | primary |
| JV-13 | Java | performance | The quadratic string trap measured: one reused StringBuilder 5.2x/11x vs + in an accumulation loop (JDK 16 JMH) | primary |
| DP-* | per language | decision points | decision-points.md: 80 entries (DP-PY-1..15, DP-C-1..11, DP-CPP-1..10, DP-RS-1..12, DP-JV-1..11, DP-JS-1..10, DP-WEB-1..11) | mixed |

## To hunt (next sessions)

Priority 2026-12-11: pivot confirmed - grounding density before chapter mass-production (was 55/22/3, now 67/11/2 after five targeted rounds). Drafting resumed for cleared DPs: Python chapters 01-09 are on main and validation-clean (01 DP-PY-1 concurrency, 02 DP-PY-3 structured records, 03 DP-PY-2 building strings with fig-03 and the JV-12 cross-link, 04 DP-PY-4 runtime choice with fig-04 and PyPy first-party numbers, 05 DP-PY-9 logging with fig-05 and new case PY-16, 06 DP-PY-7 error handling with fig-06 and new cases PY-17/PY-18, 07 DP-PY-13 sequences with fig-07 and new cases PY-19/PY-20, 08 DP-PY-12 typing with fig-08, no new cases needed, 09 DP-PY-10 collections with fig-09 and new case PY-21, 10 DP-PY-8 resource cleanup with fig-10 and new case PY-22, 11 DP-PY-11 testing with fig-11 and new case PY-23; C volume opened with chapter 01 on DP-C-1, fig-01, grounding C-01/C-02/C-03/C-04; Rust volume opened with chapter 01 on DP-RS-1, fig-01, grounding RS-20/RS-02; Java volume opened with chapter 01 on DP-JV-1, fig-01, grounding JV-02/JV-05/JV-06/JV-08; C++ volume opened with chapter 01 on DP-CPP-1, fig-01, grounding CPP-17/CPP-18/CPP-19 + CPP-13; JavaScript volume opened with chapter 01 on DP-JS-1, fig-01, grounding JS-15/JS-16/JS-17 + JS-01/JS-02; HTML/CSS volume opened with chapter 01 on DP-WEB-1, fig-01, grounding WEB-31 + WEB-03/WEB-16; decisions volume opened with chapter 01 on the DG-01/DG-05/DG-07/DG-10 rewrite-or-improve cluster, fig-01, no new cases needed; C volume chapter 02 opened on DP-C-2 (allocation), fig-02, grounding C-13/CPP-20 + DG-08/RS-02/CPP-08/09; decisions volume chapter 02 opened on DG-02 (allocation/GC ladder), fig-02, no new cases; Rust volume chapter 02 opened on DP-RS-3 (async runtime choice), fig-02, grounding RS-12/RS-16/RS-17/RS-15, no new cases; Java volume chapter 02 opened on DP-JV-2 (building strings), fig-02, new case JV-13, grounding JV-13/JV-12 + JV-03; JavaScript volume chapter 02 opened on DP-JS-2 (module systems), fig-02, no new cases, grounding JS-06/JS-13/JS-14; C++ volume chapter 02 opened on DP-CPP-2 (ownership), fig-02, new case CPP-21, grounding CPP-21/C-09/C-05; HTML/CSS volume chapter 02 opened on DP-WEB-2 (sizing units), fig-02, new case WEB-33, grounding WEB-33/WEB-18/WEB-03; decisions volume chapter 03 opened on the DG-12/DG-17/DG-18 database cluster, fig-03, no new cases; decisions volume chapter 04 opened on the DG-14/DG-15 caching cluster, fig-04, no new cases; decisions volume chapter 05 opened on DG-03 (memory-safety ladder), fig-05, no new cases; decisions volume chapter 06 opened on the DG-06/DG-09/DG-11 measure-first method, fig-06, no new cases; HTML/CSS volume chapter 03 opened on DP-WEB-4 (images), fig-03, no new cases, grounding WEB-04/WEB-10/WEB-20/WEB-28).

- Hunted 2026-12-11 (round 2): DP-RS-5 (RS-19: fusion verified, footgun documented), DP-WEB-5/11 (WEB-29: opt-in container queries in a real design system). DP-JS-2: the strongest candidate (a 1M-line CJS-to-ESM migration write-up) is not machine-readable; try Node.js release notes or a framework's ESM-only announcement instead.
- Hunted 2026-12-11 (round 3): DP-PY-12 (PY-14 community survey), DP-RS-1 (RS-20 string-type comparison), DP-WEB-3 (WEB-30 WebAIM data).
- Hunted 2026-12-11 (round 4): DP-JS-2 (JS-13 Cloudflare module workers + JS-14 chalk 5 ESM-only), DP-PY-3 (PY-15 Pydantic v2 Rust core), DP-PY-6 (PEP 544 rationale line added).
- Hunted 2026-12-11 (round 5): the Java cluster - DP-JV-2 (JV-12: JEP 280 measured), DP-JV-4 (JV-11: Netflix records adoption), DP-JV-3/9/10/11 (rationale lines: JDK docs, Oracle tutorials, JEP 378). openjdk.org JEP pages block automated fetch; used Redestad's JVM_LS write-up and javaalmanac.io instead.
- Still open (book order): DP-PY-7 (error-handling war story), DP-PY-15 (decorator-cost case), DP-RS-12 (custom iterators beyond the fusion case), DP-WEB-1/7 (grid and color). DP-JS-5 has one case + MDN guidance; consider rationale.
- Decided 2026-12-11 (user): rationale grounding added to the contract (README rule 5). DP-JV-8 and DP-RS-11 now carry rationale, not measured lines (JEP 409; Rust API Guidelines). Chapters may cite them as design evidence, clearly distinguished from measured cases.
- Still the most valuable book step: run `python build.py --check` + a real `quarto render` on a machine with Python + Quarto.
- Hunted 2026-12-11 (round 6): DP-PY-4 first-party PyPy numbers (speed.pypy.org: PyPy3.12 JIT 3.3x geometric mean vs CPython; pypy.org/performance.html: C-extension caveat, tune-algorithms-first advice).
- Hunted 2026-12-11 (round 7): DP-PY-9 logging (PY-16, bswen processor-chain war story: ~1M URLs/day, library choice ~5% vs chain reordering ~60%; groundcover guide unreadable behind a consent wall, Medium lazy-eval post blocked). Next chapters: C++ DP-CPP-1 (exceptions vs expected, grounded CPP-13/C-05), JS DP-JS-1 (asynchrony, grounded JS-01/02), HTML/CSS DP-WEB-1 (thin: hunt first), Java ch02, or the remaining Python DPs (DP-PY-5/6/14/15).
- 2026-12-12 (no hunt): Java volume manuscript/ created (00-front-matter, 01-thread-coordination on DP-JV-1 with fig-01: three concurrency cost models; no new cases, grounding JV-02/JV-05/JV-06/JV-08 already measured).
- 2026-12-11 (no hunt): Rust volume manuscript/ created (00-front-matter, 01-string-types on DP-RS-1 with fig-01 and eq-string-memory: the two-term per-N sum; no new cases, grounding RS-20/RS-02 already measured).
- 2026-12-11 (no hunt): C volume manuscript/ created (00-front-matter, 01-failure-reporting on DP-C-1 with fig-01 and eq-cleanup-review: nested-if cleanup duplication is k(k+1)/2 statements vs k in the ladder; no new cases, grounding C-01..C-04 already measured).
- Hunted 2026-12-11 (round 12): DP-PY-11 testing (PY-23: Anthropic agentic property-based testing, primary, 984 reports / 56-86% valid / numpy.random.wald fix).
- Hunted 2026-12-11 (round 11): DP-PY-8 resource cleanup (PY-22: anarc.at contextmanager gotcha, return-in-finally discards the saved exception per language reference 8.4).
- Hunted 2026-12-11 (round 10): DP-PY-10 collections (PY-21: dev.to Refactorly measured tables: pop(0) 2,500x, insert(0), out=out+[x], str += single-reference trap; also an independent confirmation of chapter 03's realloc story).
- Hunted 2026-12-11 (round 9): DP-PY-13 sequences (PY-19: oscaralsing.com timeit+getsizeof listcomp/genexp; PY-20: blog.abraham-v.com memory_profiler with GC interference; toolbly guide unreadable).
- Hunted 2026-12-11 (round 8): DP-PY-7 error handling (PY-17: twolodzko.github.io EAFP/LBYL timeit crossover; PY-18: dev.to silent-failure war story).
- Case hunting open slots (unchanged): signals adoption from major apps; first-party cost-per-request posts; YouTube encoder deep-dives; Postgres first-party war stories.

- Hunted 2026-12-12 (round 13): DP-CPP-1 (CPP-17 P2544R0 concurrency tables, CPP-18 the 2024 lock-free fix, CPP-19 CedarDB exceptions-vs-expected benchmark). Fifth volume opened: manuscript/cpp/ chapter 01 on DP-CPP-1 with fig-01-exception-scaling (2022 vs 2024 sad-path scaling) and #eq-error-path-cost. Next: JS DP-JS-1 (grounded JS-01/02), HTML/CSS DP-WEB-1 (thin: hunt first), second chapters for C/Rust/Java/C++, or remaining Python DPs (DP-PY-5/6/14/15).

- Hunted 2026-12-12 (round 14): DP-JS-1 (JS-15 V8 fast-async: three-microtick await cut to one, Promise.all 8x, await now beats hand-written chains; JS-16 unbounded Promise.all war story with the 10K-op time/memory table; JS-17 async_hooks empty-hook tax). Sixth volume opened: manuscript/javascript/ chapter 01 on DP-JS-1 with fig-01-async-costs and #eq-concurrency-wall. Next: HTML/CSS DP-WEB-1 (thin: hunt first), second chapters for C/Rust/Java/C++/JS, or remaining Python DPs (DP-PY-5/6/14/15).

- Hunted 2026-12-13 (round 15): DP-WEB-1 (WEB-31 Ben Frain measured grid-vs-flexbox paint timings: Chrome grid slightly faster, Safari flex faster, both deltas small; the dogma dies). Seventh and final language volume opened: manuscript/html-css/ chapter 01 on DP-WEB-1 with fig-01-layout-models and #eq-cls-budget. Also banked WEB-32 (GitHub CSS-in-JS to CSS Modules, 55%/25% wins) for a future styling-runtime DP. Next: second chapters for any opened volume (C, Rust, Java, C++, JS, HTML/CSS), remaining Python DPs (DP-PY-5/6/14/15), or a cross-cutting decisions/ volume chapter from DG-01.

- Written 2026-12-13 (round 16, no hunt): the decisions/ volume opened with chapter 01 "Rewrite or improve: the escalation ladder" on the DG-01/DG-05/DG-07/DG-10 cluster (no new cases; grounds on DG-06/DG-02 and RS-01/RS-04/PY-02/WEB-09). #eq-parity formalizes the big-bang stall: parity time t = (L0-P0)/(r-g), finite only if the rewrite out-ships legacy growth; fig-01-parity-race.svg draws the two scenarios. All eight manuscript dirs now live. Next: chapter 02 for any volume (candidates: C DP-C-2 or a DG-02/GC-ladder decisions ch02, DG-12/17/18 database cluster, DG-14/15 caching cluster), remaining Python DPs (DP-PY-5/6/14/15), or the standing build.py + quarto render check.

- Hunted 2026-12-13 (round 17): DP-C-2 (C-13 Leite arena benchmark on M4 Pro, CPP-20 Guzenfeld frame benchmark with nanobench + Compiler Explorer). C volume chapter 02 "Allocating memory: stack vs heap vs arena" pushed with #eq-alloc-cost and fig-02-arena-vs-heap. Process note: the new benchmark case was almost misfiled as CPP-17 (already the P2544R0 exceptions case); caught on push (pre-check), refiled as CPP-20, and the chapter refs were corrected in a follow-up commit (41c5d3ea). Next: ch02 for Rust/Java/C++/JS/HTML/CSS/decisions (candidates: decisions ch02 on DG-02 GC ladder or DG-12/17/18 databases; Rust ch02 on DP-RS-2 async; Java ch02 on DP-JV-2), remaining Python DPs (DP-PY-5/6/14/15), or the standing build.py + quarto render check.

- Written 2026-12-13 (round 18, no hunt): decisions volume chapter 02 "The allocation/GC ladder" on DG-02 (grounding PY-01/JV-01/JV-03/RS-01, no new cases). #eq-gc-budget f_GC = A*C_cycle/G (the Twitter doctrine as algebra), the fraction-vs-pause-tail distinction (Discord scheduled spikes), Instagram on both ladder sides (disabled, then re-enabled). All eight volumes now have two chapters except the six single-chapter language volumes. Next: ch02 for Rust/Java/C++/JS/HTML/CSS (Rust DP-RS-2 async, Java DP-JV-2, JS DP-JS-2 ESM), Python DPs 5/6/14/15, or the standing build.py + quarto render check.

- Written 2026-12-13 (round 19, no hunt): Rust volume chapter 02 "Choosing an async runtime" on DP-RS-3 (grounding RS-12 scheduler 10x, RS-16 production tuning, RS-17 Embassy stable, RS-15 embedded surveys, JV-01/02/06 cross-refs). #eq-task-cost T(N)=N(C_work+C_sched); blocking-call audit as a standing rule; runtime-agnostic libraries. Next: ch02 for Java (DP-JV-2)/C++ (DP-CPP-2)/JS (DP-JS-2)/HTML-CSS (DP-WEB-2), Python DPs 5/6/14/15, or the standing build.py + quarto render check.
- Written 2026-12-13 (round 20, no hunt): Java volume chapter 02 "Building strings" on DP-JV-2 (#eq-concat-cost C_loop(n) = sum |s_i| approx (n^2-n)/2 c; fig-02-concat-quadratic). New case JV-13 (BellSoft JMH on JDK 16: reused builder 5.2x at n=100, 11x at n=400; chain slowed 7.3x when n grew 4x). Process lesson: never put #eq- crossrefs inside SVG text (renders literally); the figure caption says "the chapter cost model" instead. Next: ch02 for C++ (DP-CPP-2)/JS (DP-JS-2)/HTML-CSS (DP-WEB-2), Python DPs 5/6/14/15, or the standing build.py + quarto render check.
- Written 2026-12-13 (round 21, no hunt): JavaScript volume chapter 02 "Module systems: ESM vs CommonJS" on DP-JS-2 (#eq-dead-bytes B_ship = B_used + B_dead; dead bytes are computable only when the import graph is static; fig-02-module-graphs). No new cases: grounds on JS-14 (chalk 5 pure ESM, install size less than half, zero deps), JS-06 (1.83 MB to 165 KB, dependency-first), JS-13 (module boundaries as a security boundary). Repeat slip caught by the pre-push asset check: the chapter was missing its figure embed, added before pushing (same slip as Rust ch02). Next: ch02 for C++ (DP-CPP-2 ownership, thin: hunt first) or HTML-CSS (DP-WEB-2 units, thin: hunt first), Python DPs 5/6/14/15, or the standing build.py + quarto render check.
- Hunted 2026-12-13 (round 22): DP-CPP-2 (CPP-21, ddanilov.me "shared_ptr is an anti-pattern", primary measurement + Core C++ 2022 talk: pass-by-value 999,999 calls 3,616us vs by const ref 2us - the atomic inc/dec pair per copy; 100k shared_ptr<size_t> in a vector: 200,003 allocs / 4,873,728 bytes via constructor vs 100,003 / 4,073,728 via make_shared (valgrind); 7-line shared_ptr cycle never destructs, weak_ptr fixes it; make_shared + weak_ptr keeps the fused object memory alive after use_count hits 0). C++ volume chapter 02 "Ownership" pushed with #eq-shared-count-cost and fig-02-ownership-costs. Also noted, not filed: snf.github.io libstdc++ non-atomic refcount path analysis (secondary; bank for a future shared_ptr thread-safety DP), nothingtosay0031 unique_ptr zero-cost assembly analysis (secondary; bank for a unique_ptr DP). Next: hunt then ch02 for HTML-CSS (DP-WEB-2 units), Python DPs 5/6/14/15, or the standing build.py + quarto render check.
- Hunted 2026-12-13 (round 23): DP-WEB-2 (WEB-33: Evan Minto's Internet Archive study, 2018 - instrumented root font size of real visitors, 3.08% at a non-default size, higher than IE/Edge/Opera Mini market shares; fetched via CSS-Tricks and Nicolas Hoizey write-ups since the original Medium post blocks automated fetch; conclusion: support the preference or consciously decide not to). HTML/CSS volume chapter 02 "Sizing units" pushed with #eq-user-font-size (S(u) = k*u for rem/em vs S = k for px; P(u != 1) = 3.08%) and fig-02-sizing-units. The volume set now has chapter 02 across all seven language volumes + decisions. Note: Josh Comeau's rem-vs-px mental model added to DP-WEB-2 as rationale, not measured. Next: Python DPs 5/6/14/15 (ch12+ for the Python volume), decisions ch03 (DG-12/17/18 databases or DG-14/15 caching), third chapters where a volume's DPs are grounded, or the standing build.py + quarto render check.
- Written 2026-12-13 (round 24, no hunt): decisions volume chapter 03 "The database escalation ladder" on the DG-12/DG-17/DG-18 cluster (no new cases). #eq-index-trade C_total = R*C_read(I) + W*(C_base + |I|*C_idx) models the two-sided index lever (DG-12: missing index 120 ms to 4.8 s vs the 31x-faster-query-but-slower-production postmortem); the plan-is-the-program rung (DG-17: ANALYZE fixed a 126 s query, 31M rows 168 s to 5 s); the concurrency-model rung below the planner (DG-18: WAL, single-writer model, busy timeouts); engine swap last, gated by ch01 structural limits. fig-03-database-ladder.svg (4 rungs + two-sided lever). Front-matter symbols extended (R, W, C_read(I), C_idx, C_base). All seven language volumes now have ch02; decisions has ch01-03. Next: Python ch12 (DPs 5/6/14/15, several thin: hunt first), decisions ch04 (DG-14/15 caching cluster is grounded), third chapters where a volume has 2+ grounded remaining DPs (e.g. C++ DP-CPP-3/4, Rust DP-RS-2), or the standing build.py + quarto render check.
- Written 2026-12-13 (round 25, no hunt): decisions volume chapter 04 "Caching: the bet you place on every read" on the DG-14/DG-15 cluster (no new cases). #eq-cache-bet C_get = C_rt + (1-h)(C_recompute + C_fill) < C_recompute prices the bet: the round trip is paid on every read (so cheap computations never justify a cache, DG-14), and the miss term multiplies as h drops (99% to 90% is x10). Miss-side design before hit-path tuning: DG-15 leases elect one refiller (stampede = N recomputes vs 1 serving the crowd); invalidation as the write path of caching, tied to ch03's index trade; unhardened cache failure is worse than no cache (h to zero for every key at once, load arrives as a cliff). fig-04-cache-bet.svg. Front-matter symbols extended (h, C_rt, C_recompute, C_fill). Decisions volume now ch01-04 (rewrite ladder, GC ladder, database ladder, cache bet). Next: Python ch12 (DPs 5/6/14/15, thin: hunt first), decisions ch05 (remaining DG clusters: DG-03 memory-safety ladder, DG-04/09 compiler wins, DG-06/11 measure-first), third chapters for language volumes, or the standing build.py + quarto render check.
- Written 2026-12-13 (round 26, no hunt): decisions volume chapter 05 "The memory-safety ladder" on DG-03 (no new cases; grounds on C-01/C-05 measured CVE fractions, C-04 Heartbleed as the K anchor, C-02/C-03/C-06/C-10 middle rungs, C-08/C-09 mechanical enforcement, RS-05/RS-06/RS-09 safe-language rung). #eq-memory-tax C_year = N_cve x P_mem x K: hardening/tooling shrink N_cve, mechanical enforcement shrinks K (MiraclePtr de-weaponizes use-after-free), safe-language adoption shrinks P_mem itself (Android 76% to 24%); incremental module rewrites beat big-bang per ch01 parity gate; kernel coexistence (RS-09) as the incumbency answer. fig-05-safety-ladder.svg (fraction bars + 4 rungs). One slip caught pre-push: the equation was authored without its #eq-memory-tax label (4 refs, 0 labels), fixed. Front-matter symbols extended (N_cve, P_mem, K). Decisions volume now ch01-05 (rewrite, GC, database, cache, memory-safety ladders). Next: Python ch12 (DPs 5/6/14/15, thin: hunt first), decisions ch06 (DG-04/09 compiler wins or DG-06/11 measure-first method), third chapters for language volumes, or the standing build.py + quarto render check.
- Written 2026-12-13 (round 27, no hunt): decisions volume chapter 06 "Measure first: the toolchain and the institution" on DG-06 + DG-11 + DG-09 (no new cases). #eq-perf-drift P_shipped(n) = P0 + sum g_i - sum rho_i: without a benchmark gate, regressions ship silently and decay eats compounding; with one, each rho_i is caught at merge where it costs minutes. Two halves: the per-language toolchain (DG-06: py-spy/cProfile, perf+sanitizers+fuzzers, async-profiler, DevTools/CWV; the recurring finding that the guessed bottleneck is not the real one, JV-04/PY-10) and the institution (DG-11 rustc-perf model: fixed suite, always-on runner, regressions block merges; CPP-12 harness 3 days beat a month of optimizing; DG-09 Canonical/Uber PGO as the institution aimed at speed). Closes the volume arc: ch01-05 ladders all start from a number; ch06 is where numbers come from. One pre-push catch: the eq label was on its own line instead of the $$ line (FORMAT.md violation), fixed. Front-matter symbols extended (g_i, rho_i, P_shipped(n)). Decisions volume ch01-06. Next: Python ch12 (DPs 5/6/14/15, thin: hunt first), third chapters for language volumes, remaining DG clusters, or the standing build.py + quarto render check.
- Written 2026-12-13 (round 28, no hunt): HTML/CSS volume chapter 03 "Images: the heaviest decision on the page" on DP-WEB-4 (no new cases; the volume's best-grounded DP: WEB-04 native lazy loading + the over-lazy-loading LCP follow-up, WEB-10 arXiv format study, WEB-20 AVIF 12-43% smaller than WebP on every tested photo, WEB-28 Wikimedia Thumbor). #eq-image-bytes B_img = sum_i min_f B_f(i,q) with the measured range B_AVIF in (0.57..0.88) of B_WebP: the min is per-browser (picture + type sources + JPEG fallback) and the range has a date on it (re-benchmark defaults). Geometry: intrinsic width/height makes the reserved slot contribute zero to ch01's @eq-cls-budget; loading split by viewport position (eager LCP, native lazy below the fold); pipeline rung (on-demand variants keep the format decision renewable). fig-03-image-decisions.svg. Front-matter symbols extended (B_f(i,q), B_img). Validation clean first try. Next: hunt then ch03+ for C/Rust/Java/C++/JS (grounded candidates: Rust DP-RS-5 iterators via RS-19; C++ DP-CPP-4 via CPP-16; JS TypeScript DPs via JS-04/05; Java DP-JV-4 records via JV-11 - several are single-case: check DP lines first), Python ch12 (DPs 5/6/14/15, thin), or the standing build.py + quarto render check.

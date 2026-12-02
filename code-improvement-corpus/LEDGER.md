# Case Ledger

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

## To hunt (next sessions)

- HTML/CSS: INP/CLS case studies beyond Telegraph; video/media optimization (Netflix encoding).
- Java: first-party low-latency trading GC case studies.
- Cross: "cost per request" engineering posts; big-bang vs strangler outcomes compared on real projects.
- C: bounded string API adoption data; updated MSRC/Chromium mitigation statistics.
- C++: allocator case studies (jemalloc/mimalloc adoptions); PGO case studies beyond Chromium.
- Python: py-spy adoption stories at scale; thread-to-asyncio migrations with measured numbers.
- JS: React Compiler / partial-hydration measurements on real sites.
- Rust: tokio-vs-sync rewrites; embedded (no_std) case studies.

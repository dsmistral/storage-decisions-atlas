successfully downloaded text file (SHA: 0c39f73ec9b19eaee43b4a0db2cdf6a1e1a55841)# C cases

## C-01: Half of curl's vulnerabilities are C mistakes
- Source: [half of curl's vulnerabilities are C mistakes](https://daniel.haxx.se/blog/2021/03/09/half-of-curls-vulnerabilities-are-c-mistakes/) (primary)
- Context: curl, ~180k lines of C, decades of CVE history.
- Problem: Classifying CVEs showed the single biggest category of security bugs was plain C mistakes (memory handling), not design flaws.
- Change: Measurement itself, then targeted practices (see C-02).
- Measured result: ~50% of curl CVEs classified as C mistakes at the time of writing.
- Transferable rule: Count and classify your own CVEs and near-misses; the dominant bug class tells you where improvement effort pays most.

## C-02: Keeping curl safe: concrete practices
- Source: [Keeping curl safe](https://daniel.haxx.se/blog/2021/12/13/keeping-curl-safe/) (primary); [Writing C for curl](https://daniel.haxx.se/blog/2025/04/07/writing-c-for-curl/) (primary); interview: [curl's Daniel Stenberg on Securing 180,000 Lines of C Code](https://thenewstack.io/curls-daniel-stenberg-on-securing-180000-lines-of-c-code/) (secondary)
- Context: curl team's ongoing hardening program.
- Problem: How to keep a widely deployed C codebase safe with limited maintainers.
- Change: A stack of practices: memory-safe internal APIs and conventions, strict code review, fuzzing (OSS-Fuzz, CI), static analysis, disciplined CVE process, and deliberately small, simple code paths.
- Measured result: Long-running reduction in vulnerability rate relative to code size; see the posts for program details.
- Transferable rule: In C, security improvement is a process (fuzzing + analysis + review + conventions), not a single fix; buy it as a pipeline, not a patch.

## C-03: SQLite "Defense Against the Dark Arts"
- Source: [Defense Against The Dark Arts](https://www.sqlite.org/security.html) (primary)
- Context: SQLite, the most widely deployed database engine, facing untrusted input everywhere.
- Problem: C code must survive fully hostile inputs and hostile environments.
- Change: Extreme defensive engineering: 100% MC/DC branch test coverage, assertions, defensive API design (bounded copies), hostile-input testing, and rules for how untrusted data is handled.
- Measured result: 100% branch test coverage (MC/DC) claimed and maintained by the project.
- Transferable rule: For C, branch coverage (not line coverage) plus assertions is a concrete, measurable security bar; SQLite shows the ceiling of what is achievable.

## C-04: Heartbleed
- Source: [Heartbleed official disclosure site](https://heartbleed.com/) (primary)
- Context: OpenSSL TLS heartbeat extension, 2012-2014.
- Problem: A missing bounds check (`memcpy` with attacker-controlled length, no allocation-size validation) leaked server memory to anyone.
- Change: The one-line bounds fix; the industry response (fuzzing, memory-safe rewrites, funding for critical OSS).
- Measured result: One of the most impactful CVEs ever (CVE-2014-0160); unquantified scope of leaked secrets.
- Transferable rule: Every `memcpy(dst, src, n)` where `n` is attacker-influenced is a potential Heartbleed; in C, bounds checks are the whole game, and tooling must assume humans forget.

## C-05: ~70% of Microsoft's security patches are memory safety issues
- Source: [A proactive approach to more secure code, MSRC](https://msrc.microsoft.com/blog/2019/07/a-proactive-approach-to-more-secure-code/) (primary); companion: [We need a safer systems programming language](https://www.microsoft.com/en-us/msrc/blog/2019/07/we-need-a-safer-systems-programming-language) (primary)
- Context: Microsoft MSRC, CVE classification across their C/C++ estate.
- Problem: The same memory safety bug classes recur every year across all Microsoft products.
- Change: Statistical measurement, then strategy: prefer memory-safe languages for new code, and memory-safety tooling for existing C/C++.
- Measured result: ~70% of CVEs MSRC patched in a sampled period were memory safety issues.
- Transferable rule: This number is the baseline argument for the whole "safe rewrite vs harden C" decision; see DG-03.

## C-06: OSS-Fuzz: continuous fuzzing as infrastructure
- Source: [OSS-Fuzz documentation](https://google.github.io/oss-fuzz/) (primary); news: [Google's AI-powered OSS-Fuzz tool finds 26 vulnerabilities in open-source projects](https://thehackernews.com/2024/11/googles-ai-powered-oss-fuzz-tool-finds.html) (secondary)
- Context: Google's continuous fuzzing service for critical open source (curl, OpenSSL, SQLite among its targets).
- Problem: Memory-safety bugs in widely deployed C/C++ code (see C-01, C-04).
- Change: Coverage-guided fuzzing with sanitizer builds run continuously for hundreds of projects; AI-assisted bug triage added later.
- Measured result: Thousands of bugs found across hundreds of projects over the program's life; a single late-2024 AI run reported 26 new vulnerabilities (figures in the linked sources).
- Transferable rule: Fuzzing finds the bug classes humans miss; wire it into CI as permanent infrastructure, not as a one-off audit.

## C-07: Linux kernel retires strlcpy for strscpy
- Source: [strscpy() and the hazards of improved interfaces, LWN](https://lwn.net/Articles/659214/) (primary); [Ushering out strlcpy, LWN](https://lwn.net/Articles/905777/) (primary); removal patch: [string: Remove strlcpy(), LKML](https://lkml.iu.edu/2401.2/03617.html) (primary)
- Context: The Linux kernel's string handling API surface.
- Problem: `strlcpy` reads the source buffer to compute its return value even when truncating, and its API hides overflows, inviting subtle bugs.
- Change: Introduce `strscpy` (bounded, returns negative errno on truncation, never reads past the bound) and mechanically convert callers, then delete `strlcpy` from the kernel entirely (2024).
- Measured result: `strlcpy` no longer exists in mainline; hundreds of call sites migrated to the safer API.
- Transferable rule: Fixing a dangerous-but-ubiquitous API is a two-step program: ship the safe replacement first, convert mechanically, then delete the old one. An API you keep "for compatibility" keeps producing bugs.

## C-08: Chromium's memory-safety program and mitigation data
- Source: [Memory safety, Chromium security pages](https://www.chromium.org/Home/chromium-security/memory-safety/) (primary)
- Context: Chromium's security team, one of the largest C++ deployments.
- Problem: Memory safety bugs dominated severe security bugs (around 70% of severe security bugs, per the page).
- Change: A layered strategy: mitigations in existing C++ (MiraclePtr/backup-ref_ptr, CFI, sandboxing), plus new code in memory-safe languages (Rust), with public tracking of the numbers.
- Measured result: The page tracks the fraction of severe bugs that are memory-safety issues and the mitigation coverage; see current figures there.
- Transferable rule: For an existing C++ estate you cannot rewrite, mitigations (safer pointers, sandboxing, CFI) are measurable, deployable wins while safe-language adoption proceeds.

## C-09: MiraclePtr: eliminating use-after-free in existing C++
- Source: [Use-after-freedom: MiraclePtr, Google Security Blog](https://security.googleblog.com/2022/09/use-after-freedom-miracleptr.html) (primary); follow-up: [MiraclePtr: protecting users from use-after-free vulnerabilities on more platforms](https://security.googleblog.com/2024/01/miracleptr-protecting-users-from-use.html) (primary)
- Context: Chromium's C++ codebase, where use-after-free was a dominant exploitable bug class.
- Problem: Rewriting or fixing every use-after-free site by hand was not feasible.
- Change: Deploy `raw_ptr<T>`/BackupRefPtr ("MiraclePtr") for heap pointers: pointer references keep freed memory quarantined, so use-after-free in protected code stops being exploitable.
- Measured result: Chrome reports the protected pools eliminated exploitable use-after-free in covered code, with protection extended to more platforms in the 2024 follow-up; see the posts for coverage numbers.
- Transferable rule: A safe smart-pointer type plus a mechanical pointer migration can de-weaponize an entire bug class in a huge existing C++ codebase, without a rewrite.

## C-10: AddressSanitizer: the tool that finds what review cannot
- Source: [AddressSanitizer: A Fast Address Sanity Checker, USENIX ATC 2012](https://www.usenix.org/system/files/conference/atc12/atc12-final39.pdf) (primary paper); patterns write-up: [Finding bugs with AddressSanitizer, Microsoft C++ Team Blog](https://devblogs.microsoft.com/cppblog/finding-bugs-with-addresssanitizer-patterns-from-open-source-projects/) (primary)
- Context: Google-built sanitizer, deployed across Chromium and many OSS projects.
- Problem: Memory errors (heap/stack overflows, use-after-free) that survive review, tests, and fuzzing.
- Change: Compile-time instrumentation plus a shadow-memory runtime that checks every memory access at modest overhead.
- Measured result: The paper reports hundreds of previously unknown bugs found in Chromium and other large projects during evaluation; the MS post catalogs recurring bug patterns found across OSS.
- Transferable rule: Sanitizer builds find real bugs at a rate review never matches; make an ASan build part of CI for all C/C++ (pairs with C-06 fuzzing).

## C-11: OpenSSL 3.0: the provider refactor
- Source: [OpenSSL 3.0 update on architecture, FIPS, OpenSSL Blog](https://openssl.org/blog/blog/2019/11/07/3.0-update) (primary); [OpenSSL in Red Hat Enterprise Linux 10: From engines to providers, Red Hat](https://www.redhat.com/en/blog/openssl-3-providers-rhel-10) (primary)
- Context: The world's most widely used TLS/crypto library, a very large C codebase with decades of API history.
- Problem: The legacy "engine" architecture made algorithm implementations hard to swap, audit, and keep FIPS-compliant.
- Change: Refactor to a provider architecture: algorithm implementations live behind a stable core API and can be loaded at runtime.
- Measured result: Shipping since 3.0 (2021) and adopted in RHEL 10's crypto stack; the refactor's value is modularity and compliance rather than raw speed.
- Transferable rule: Not every improvement is a speedup: re-architecting the extension points of a huge C library (stable core, swappable modules) is how you make security audits and compliance tractable.

## C-12: OpenSSL CVEs by version: the refactored era in numbers
- Source: [OpenSSL CVEs by version: 1.0.2 to 4.x, LegacyMind](https://www.legacymind.de/en/knowledge/openssl-cves) (secondary); raw data: [OpenSSL vulnerability advisories](https://www.openssl.org/news/vulnerabilities.html) (primary)
- Context: Follow-up to C-11: what the 3.x provider-era CVE record looks like against 1.x.
- Problem: Does a large architectural refactor change the vulnerability curve?
- Change: None in this case; this is the measurement side: CVE counts and severity distributions per major version line, from the official advisory list.
- Measured result: The analysis compares CVE counts and severities across 1.0.2/1.1.1/3.x (figures at the source); interpret with care since 3.x is younger and its advisory cadence differs.
- Transferable rule: After a big refactor, go back and measure the bug curve against the old era, with the caveats stated; without that loop, architectural claims stay unfalsifiable (DG-11's spirit applied to security).

## C-13: Arena allocator vs malloc/free, measured at a million allocations
- Source: [Memory Magic Part 2: The Arena Allocator, Andre Leite](https://andreleite.com/posts/2025/nstl/virtual-memory-arena-allocator/) (primary measurement, implementation shown in the post)
- Context: A stress benchmark on an M4 Pro: 1 million small, randomly-sized objects allocated, then all released; virtual-memory-backed arena (reserve, commit on demand, reset).
- Problem: General-purpose allocators pay for flexibility (lock, free-list search, per-block metadata) on every allocation, even when the workload's lifetimes come in groups.
- Change: Compare malloc/free per object against an arena: large upfront block, pointer-bump allocation, single reset to release everything; scoped arenas for nested lifetimes.
- Measured result: malloc about 8.77 ms to allocate and about 15.07 ms to free; arena about 0.84 ms to allocate (10.44x faster) and about 42 ns to reset (roughly 358,000x faster). The post also argues the lifetime-grouping "limitation" is the feature: it structurally removes use-after-free and leak classes for that data.
- Transferable rule: When a set of objects is born together and dies together, replace N individual release decisions with one reset; the general allocator is serving a need most call sites do not have.
- When not to apply: objects with genuinely independent lifetimes (caches, long-lived shared structures) still need the heap with a documented owner.

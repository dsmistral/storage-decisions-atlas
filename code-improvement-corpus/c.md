# C cases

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

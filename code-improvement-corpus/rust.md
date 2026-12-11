# Rust cases

## RS-01: Discord: Go to Rust for ReadStates
- Source: [Why Discord is switching from Go to Rust](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) (primary)
- Context: Discord's ReadStates service, hot path for every message sent.
- Problem: Go's GC forced repeated latency spikes; at the time the GC ran on a schedule (about every 2 minutes), causing spikes exactly when the service was busiest.
- Change: Rewrote the service in Rust (no GC), keeping the same design otherwise.
- Measured result: Spikes eliminated; the Rust version met latency requirements where Go could not, at the same scale. See the post for the latency graphs.
- Transferable rule: The GC pause profile, not language syntax, decides whether a language fits a latency-critical service. Rewrite decisions should be justified by measured GC/latency behavior (see DG-01).

## RS-02: Cloudflare: ~100 TB of memory saved in the 1.1.1.1 DNS cache
- Source: [How we saved 100 terabytes of memory by optimizing 1.1.1.1's DNS cache](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/) (primary)
- Context: The 1.1.1.1 resolver, Rust codebase, planet-scale cache.
- Problem: Per-entry overhead in the cache structure, multiplied across billions of entries, consumed enormous memory.
- Change: Data-structure surgery: replacing the cache's internal representation to amortize per-entry overhead.
- Measured result: ~100 TB of memory saved across the fleet.
- Transferable rule: At scale, per-entry constant factors are the memory story; measure sizeof-your-structure times N before blaming the language.

## RS-03: Stylo: Rust made Firefox CSS styling parallel
- Source: [Inside a super fast CSS engine: Quantum CSS (aka Stylo)](https://hacks.mozilla.org/2017/08/inside-a-super-fast-css-engine-quantum-css-aka-stylo/) (primary); [Fearless Concurrency in Firefox Quantum](https://blog.rust-lang.org/2017/11/14/Fearless-Concurrency-In-Firefox-Quantum/) (primary); [Entering the Quantum Era](https://hacks.mozilla.org/2017/11/entering-the-quantum-era-how-firefox-got-fast-again-and-where-its-going-to-get-faster/) (primary)
- Context: Firefox's CSS engine, rewritten from Gecko C++ in Rust (originating in Servo).
- Problem: Style recalculation was single-threaded C++, where parallelizing had repeatedly failed on data races.
- Change: Rust's ownership model made parallel style traversal safe to write; plus technique-level wins (copy-on-write style sharing, SIMD text measurement).
- Measured result: Firefox got substantially faster (the Quantum era); Stylo parallelized work that C++ could not safely parallelize.
- Transferable rule: A safe language's real performance payoff can be the *courage to parallelize*: concurrency that was too risky to attempt in C++ becomes routine.

## RS-04: Cloudflare Pingora: Rust proxy replacing NGINX
- Source: [Cloudflare just got faster and more secure, powered by Rust](https://blog.cloudflare.com/20-percent-internet-upgrade/) (primary)
- Context: Cloudflare's edge proxy handling a large fraction of internet traffic.
- Problem: NGINX's connection model and C codebase limited connection reuse and carried memory-safety risk.
- Change: Pingora: a Rust-based proxy with a different connection handling model.
- Measured result: Faster, more reliable, more secure edge (the post calls it the "20% internet upgrade"); details in the post.
- Transferable rule: Language and architecture change together when the incumbent's model, not just its speed, is the limit.

## RS-05: Android: memory safety vulnerabilities fall as Rust adoption grows
- Source: [Eliminating Memory Safety Vulnerabilities at the Source, Google Security Blog](https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html) (primary); [Rust in Android: move fast to fix things](https://blog.google/security/rust-in-android-move-fast-fix-things/) (primary)
- Context: Android Open Source Project, incremental Rust adoption since 2019.
- Problem: Memory safety vulnerabilities dominated Android CVEs for years.
- Change: New code increasingly written in Rust; existing C/C++ code kept but constrained.
- Measured result: Memory safety vulnerabilities fell from ~76% of Android CVEs in 2019 to ~24% in 2024 as Rust adoption scaled; Rust code showed much lower vulnerability density per line.
- Transferable rule: The strongest dataset on "safe language adoption reduces CVEs"; new-code Rust adoption moved a whole platform's vulnerability curve (see DG-03).

## RS-06: Cloudflare ROFL: rewriting an NGINX module in Rust
- Source: [ROFL with a LOL: rewriting an NGINX module in Rust](https://blog.cloudflare.com/rust-nginx-module) (primary)
- Context: A Cloudflare NGINX module (originally in C, then Lua).
- Problem: Maintenance and safety burden of the existing implementation.
- Change: Rewrote the module in Rust against the NGINX C API.
- Measured result: Safer, more maintainable module at the same performance envelope; see the post.
- Transferable rule: Module-level rewrites (not whole-system) are a cheap, low-risk way to eat memory-safety risk incrementally.

## RS-07: Fish shell 4.0: the C++ to Rust port
- Source: [Fish 4.0: The Fish Of Theseus](https://fishshell.com/blog/rustport/) (primary)
- Context: fish, a widely used interactive shell, ported from C++ to Rust and shipped as 4.0.
- Problem: Long-term maintainability and memory safety of a large C++ codebase.
- Change: Incremental component-by-component port (the Theseus-ship approach) with no user-facing feature freeze; released as Rust 4.0.
- Measured result: Shipped; the post documents the porting strategy and outcome.
- Transferable rule: Even a mature, user-facing interactive program can be ported incrementally without stopping development; big-bang is a choice, not a requirement.

## RS-08: Rust in Windows drivers
- Source: [Towards Rust in Windows Drivers, Microsoft Community Hub](https://techcommunity.microsoft.com/blog/windowsdriverdev/towards-rust-in-windows-drivers/4449718) (primary)
- Context: Microsoft's Windows driver ecosystem, kernel-adjacent C code.
- Problem: Memory safety in kernel-adjacent code (see C-05).
- Change: Tooling and APIs enabling Windows drivers to be written in Rust.
- Measured result: Program stage; see the post.
- Transferable rule: Even ABI-frozen, conservative ecosystems can admit a safe language incrementally when the tooling respects the boundary.

## RS-09: Rust in the Linux kernel
- Source: [The state of the kernel Rust experiment, LWN](https://lwn.net/Articles/1050174/) (primary); [rust: conclude the Rust experiment, LWN](https://lwn.net/Articles/1050308/) (primary)
- Context: The Linux kernel, the most conservative large C codebase in production.
- Problem: Memory safety at kernel level.
- Change: Rust support merged into mainline (6.1, 2022) and later formally moved out of experimental status.
- Measured result: Rust is officially a non-experimental part of the kernel; see the LWN articles.
- Transferable rule: When the most conservative systems project on earth adopts a safe language incrementally, incumbency is not a permanent defense for C; plan migrations as coexistence.

## RS-10: AWS Firecracker: Rust microVMs for serverless
- Source: [Announcing the Firecracker Open Source Technology, AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/firecracker-open-source-secure-fast-microvm-serverless/) (primary)
- Context: The virtualization layer behind AWS Lambda and Fargate.
- Problem: Traditional VMs and containers were too heavy (startup time, memory overhead, attack surface) for multi-tenant serverless at scale.
- Change: Built Firecracker in Rust: minimal device model, microVMs with tiny memory footprint and very fast startup.
- Measured result: MicroVM startup in about 125 ms and a small per-VM memory overhead (figures in the announcement); it now underpins Lambda and Fargate.
- Transferable rule: Rust's safety plus small runtime makes it a fit for the security-critical, latency-sensitive layer of infrastructure; the security benefit and the performance benefit came from the same rewrite.

## RS-11: Meilisearch: allocator swap as an incident investigation
- Source: [The good, the bad, and the leaky: jemalloc, bumpalo, and mimalloc in Meilisearch](https://www.meilisearch.com/blog/memory-leak-investigation) (primary)
- Context: Meilisearch, a Rust search engine.
- Problem: Apparent memory leaks and allocator trade-offs in production profiles.
- Change: Systematic comparison of system, jemalloc, bumpalo, and mimalloc allocators, then deliberately overriding the default allocator.
- Measured result: Improved, more predictable memory behavior after choosing the right allocator for their workload; details in the post.
- Transferable rule: Even in a memory-safe language, the allocator is part of your memory story; profile allocations before blaming your code.

## RS-12: Tokio: making the scheduler 10x faster
- Source: [Making the Tokio scheduler 10x faster, Tokio blog](https://tokio.rs/blog/2019-10-scheduler) (primary)
- Context: Tokio, the dominant async runtime for Rust, scheduler redesign in 2019.
- Problem: The original work-stealing scheduler had overhead (cross-thread stealing, atomic contention, wasted wake-ups) that dominated latency for small tasks.
- Change: Scheduler redesign: per-core local run queues with a backup injector, LIFO slot for message-passing wake-ups, and other cache-conscious choices.
- Measured result: Around 10x faster on affected benchmarks (per the post).
- Transferable rule: Runtime internals decide async performance; when tasks are small, scheduling overhead is the program. The fix pattern (local queues + LIFO slot + fewer atomics) is mechanical sympathy (JV-06) applied to a runtime.

## RS-13: InfluxDB 3 (IOx): why the time-series database moved from Go to Rust
- Source: [Announcing InfluxDB IOx, InfluxData](https://www.influxdata.com/blog/announcing-influxdb-iox/) (primary); analysis: [InfluxDB v3: Why Rust beat Go for time-series database, The New Stack](https://thenewstack.io/influxdb-v3-why-rust-beat-go-for-time-series-database/) (secondary); deep dive: [Engineering a Time Series Database Using Open Source: Rebuilding InfluxDB 3 in Apache Arrow and Rust, InfoQ](https://www.infoq.com/articles/timeseries-db-rust/) (primary)
- Context: InfluxData rebuilding their time-series database core on Arrow/DataFusion.
- Problem: The Go-based engine hit GC pressure and memory control limits at high-cardinality, high-throughput workloads.
- Change: New core written in Rust on Apache Arrow (columnar, zero-copy) and DataFusion, with object storage as the source of truth.
- Measured result: See the InfoQ deep dive for the architecture and performance rationale.
- Transferable rule: Go's GC and Rust's control over memory layout are the recurring axis in Go-to-Rust decisions (cf. RS-01); the trigger is usually memory control, not raw speed.

## RS-14: AWS: sustainability and cost with Rust
- Source: [Sustainability with Rust, AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/sustainability-with-rust/) (primary)
- Context: AWS examining fleet-wide implications of Rust adoption.
- Problem: Compute energy and cost per unit of work at AWS scale.
- Change: Prefer Rust for performance-sensitive infrastructure; measured the energy/carbon/cost effects.
- Measured result: The post reports power-consumption and cost implications of moving workloads to Rust; figures in the post.
- Transferable rule: Language choice is an energy and cost decision, not just an engineering-preference decision; the same efficiency that cuts CPU also cuts power and carbon (ties to DG-09).

## RS-15: Embedded Rust in production: experience reports
- Source: [Embedded Rust in Production 2025, OneVariable (James Munns)](https://onevariable.com/blog/embedded-rust-production/) (primary); [Embedded Rust in Production ..?, Pascal Lohr](https://blog.lohr.dev/embedded-rust) (primary)
- Context: Practitioner surveys and first-person reports of running Rust (`no_std` and full std) on microcontroller firmware in shipping products.
- Problem: Firmware is traditionally C/C++ with weak safety guarantees and hard-to-test concurrency.
- Change: Teams adopted Rust with embedded-hal, RTIC/Embassy async frameworks, and careful `no_std` trade-offs.
- Measured result: Experience-level: both reports describe what worked, what tooling still lacks, and where Rust beats C in practice on small hardware.
- Transferable rule: The safe-language migration wave now reaches bare-metal; the deciding factors are ecosystem maturity (HALs, RTIC/Embassy) and CI-hardware testing, not language risk.

## RS-16: Tuning async Rust for production
- Source: [Performance and Debugging: Tuning Async Rust for Production, RantAI](https://www.rantai.dev/blog/performance-and-debugging-tuning-async-rust-for-production) (secondary)
- Context: Production Tokio services, post-adoption tuning (complements RS-12's scheduler redesign).
- Problem: Default runtime settings and accidental blocking calls degrade async services in ways that do not show in code review.
- Change: Runtime configuration (worker counts, blocking pools), blocking-call auditing, and tracing-based debugging.
- Measured result: Experience-level; the post catalogs the recurring misconfigurations and their fixes.
- Transferable rule: Async runtimes need production tuning like JVMs do (cf. JV-03/JV-04): audit for accidental blocking, size the runtime to the workload, and verify with tracing rather than assumptions.

## RS-17: Embassy reaches stable: embedded async Rust matures
- Source: [Embassy crates released and Rust stable support, Embassy blog](https://embassy.dev/blog/embassy-hals-released/) (primary)
- Context: The Embassy embedded async framework and its hardware abstraction crates.
- Problem: Embedded Rust previously required nightly compilers and moving APIs, a real adoption blocker for production firmware (see RS-15).
- Change: HAL crates published with stable Rust support, removing the nightly dependency for common targets.
- Measured result: Milestone-level: stable-channel embedded async becomes practical; see the post for scope.
- Transferable rule: Language migration waves follow their toolchains: a safe-language rewrite becomes an option only when the ecosystem removes its nightly/instability blockers (closes the loop RS-15 opened).

## RS-18: Compile-time engineering in Rust workspaces: features, crates, linkers
- Source: [Tips for Faster Rust Compile Times, corrode Rust Consulting](https://corrode.dev/blog/tips-for-faster-rust-compile-times/) (secondary, practitioner-maintained and updated)
- Context: Large Rust projects where build time taxes iteration; tips ordered by impact; servo and vector make heavy use of workspaces for exactly this reason.
- Problem: A big single crate recompiles everything on any change; the same dependency built with different feature sets across crates multiplies builds; link time dominates incremental rebuilds.
- Change: Split crates into workspace members; prune dependency features (cargo-features-manager); unify workspace feature sets (cargo-hakari); skip codegen with cargo check; benchmark faster linkers (LLD is default on x86_64-unknown-linux-gnu since Rust 1.90; mold and Wild are options); compile heavy deps as dylibs for incremental work.
- Measured result: Disabling bindgen's default clap feature cut rust-rocksdb builds by ~13s (debug) and ~9s (release); cargo-hakari's documentation reports up to 50%+ faster consecutive builds in feature-split workspaces; a -Z time-passes example attributes 0.614s of a 3.836s build profile to the link step.
- Transferable rule: Compile time is an architecture property: crate boundaries, feature flags, and linker choice are the levers; profile with cargo build --timings and -Z time-passes before rearranging anything (the measured version of DP-RS-7's rule).
- When not to apply: Small single-crate projects where the tooling overhead exceeds the seconds saved.

## RS-19: Iterator fusion is real, and iterator composition has a semantic footgun
- Source: [Rust's iterators optimize nicely - and contain a footgun, Nicole Tietz-Sokolskay](https://ntietz.com/blog/rusts-iterators-optimize-footgun/) (secondary, practitioner with reproducible experiment)
- Context: The recurring claim that map/filter "iterates twice"; tested on stable Rust, release target, via compiler explorer.
- Problem/Question: Do composed iterators cost extra passes, or does the compiler fuse them like GHC does for Haskell? And what breaks when developers trust "iterators are more idiomatic" and mechanically convert loops to chains?
- Change: Compiled three equivalent programs (filter+map, filter_map, and a hand-written for loop) to assembly; then examined a real debugging case where a spawn-then-join loop was mechanically rewritten as a single map(...).for_each(...) chain.
- Measured result: The three versions compiled to the *exact same assembly* - arbitrary iterator composition is fused down to a loop by the compiler, so the abstraction is free (confirming DP-RS-5). The footgun is semantic, not performance: the rewritten chain created and joined each handle in one pass, serializing work that used to overlap, and the fix was collect() first, then join.
- Transferable rule: Choose iterators for zero-cost and safety (DP-RS-5 holds, measured at the assembly level); but composition changes pass structure - when two passes are the point (spawn all, then join all), collect explicitly.
- When not to apply: If you need the two-pass structure, the for-loop version is not un-idiomatic; it is the correct expression of intent.

## RS-20: Choosing a string type for the Sentry Rust SDK: size, clone cost, and SSO, measured
- Source: [Choosing a more optimal String type, Swatinem](https://swatinem.de/blog/optimized-strings/) (primary, practitioner profiling the Sentry Rust SDK)
- Context: Profiling the SDK's overhead: strings are immutable, cloned often (scope/tags copied into every event), mostly optional, and presumably small.
- Problem: Cloning and freeing Strings showed up in profiles; the type needed O(1) clone, size_of::<T>() == size_of::<Option<T>>() for the ubiquitous Options, no larger than String, ideally SSO, without a reallocation roundtrip on creation.
- Change: Compared the whole field - String, Arc<str>, arcstr, kstring, smol_str (rust-analyzer's), compact_str, flexstr, smartstring - on size_of, Option layout, clone cost, SSO, mutability.
- Measured result: size_of: String 24 bytes, Arc<str> 16, arcstr 8; smol_str 24 with 23-byte SSO and O(1) clones; compact_str/smartstring have SSO but O(n) clones and/or larger Option size. No free lunch: SSO types are not Option-optimized, small types lack SSO. Conclusion: smol_str for SSO, arcstr for pure size, Arc<str> to avoid a new dependency; hide the choice behind an opaque newtype so the implementation can change without breaking the API.
- Transferable rule: The string-type decision of DP-RS-1 is a measured trade between clone cost, per-value size, and Option layout - and the API answer is to wrap it in a newtype so the trade can be revisited (the same lesson as RS-02 at internet scale, here at SDK scale).
- When not to apply: Code that holds a handful of long-lived Strings never notices; this matters when strings are cloned per event/message.

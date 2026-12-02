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

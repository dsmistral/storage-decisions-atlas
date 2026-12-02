# C++ cases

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

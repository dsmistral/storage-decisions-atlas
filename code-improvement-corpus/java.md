# Java cases

## JV-01: Netflix on Generational ZGC
- Source: [Bending pause times to your will with Generational ZGC](https://netflixtechblog.com/bending-pause-times-to-your-will-with-generational-zgc-256629c9386b) (primary)
- Context: Netflix's large-memory JVM services.
- Problem: GC pause times and tail latencies with earlier collectors on huge heaps.
- Change: Adopt generational ZGC and tune allocation behavior around it.
- Measured result: Pause times kept low and stable regardless of heap size; the post walks the tuning.
- Transferable rule: For latency-sensitive JVM services, collector choice is a first-order decision; generational ZGC made huge heaps compatible with low pauses.

## JV-02: Netflix adopts virtual threads
- Source: [Netflix Adopts Virtual Threads: a Case Study on Performance and Pitfalls, InfoQ](https://www.infoq.com/news/2024/08/netflix-performance-case-study/) (primary); first-party: [Java 21 Virtual Threads - Dude, Where's My Lock?](https://netflixtechblog.com/java-21-virtual-threads-dude-wheres-my-lock-3052540e231d) (primary)
- Context: Netflix's Java 21 migration.
- Problem: Thread-pool-based concurrency limits throughput and complicates code.
- Change: Adopt Project Loom virtual threads; then debug surprising performance behavior caused by pinning (synchronized blocks) and lock contention.
- Measured result: CPU savings in network-IO-heavy services, plus a documented list of pitfalls (pinning under `synchronized`, pool misuse).
- Transferable rule: Virtual threads change the cost model of concurrency in Java, but adoption surfaces hidden pins; profile for pinning, do not assume the win.

## JV-03: Twitter's JVM performance tuning
- Source: [Everything I Ever Learned About JVM Performance Tuning @Twitter (Attila Szegedi, talk)](https://www.slideshare.net/aszegedi/everything-i-ever-learned-about-jvm-performance-tuning-twitter) (primary talk); notes: [Notes on Everything I Ever Learnt About JVM Performance Tuning at Twitter](https://processoveroutcome.substack.com/p/notes-on-everything-i-ever-learnt) (secondary)
- Context: Twitter's massive JVM fleet, years of tuning.
- Problem: Throughput and latency at Twitter scale; earlier defaults wasted memory and CPU.
- Change: A body of tuning doctrine: allocation-rate reduction first, collector selection, heap sizing, compressed oops, avoiding premature object churn.
- Measured result: Doctrine validated across production; the talk compiles concrete rules of thumb.
- Transferable rule: JVM performance work is mostly about *allocation rate* and *object lifetime*, not about tweaking collector flags first.

## JV-04: Flame graphs as the method: async-profiler
- Source: [Profiling Lock Contention in Java with Flamegraphs and Linux perf](https://medium.com/@praveen.nishchal/performance-engineering-profiling-lock-contention-in-java-with-flamegraphs-and-linux-perf-afd3b71da86e) (secondary); representative case: [I Profiled Our Java App With async-profiler. The Results Were Embarrassing](https://naveen-metta.medium.com/i-profiled-our-java-app-with-async-profiler-the-results-were-embarrassing-fc17d974558f) (secondary)
- Context: Production JVM services.
- Problem: Guessing where CPU and lock contention go.
- Change: async-profiler + perf + flame graphs to find actual hot spots (often surprising: serialization, logging, lock convoys).
- Measured result: Case-level; the recurring finding is that the guessed bottleneck is not the real one.
- Transferable rule: The method (sampling profiler, flame graphs) is itself the improvement; adopt it before optimizing anything.

## JV-05: Virtual threads after JDK 24
- Source: [Virtual Threads after JDK 24: What Changed for Production Java, InfoQ](https://www.infoq.com/articles/virtual-threads-after-jdk24/) (primary)
- Context: Evolution of Project Loom beyond Netflix's adoption (JV-02).
- Problem: Early virtual threads pinned when calling `synchronized` blocks, capping the win.
- Change: JDK 24 removed the `synchronized` pinning limitation; the article surveys what this changes for production adoption.
- Measured result: See article for the production implications and remaining caveats.
- Transferable rule: Platform evolution invalidates earlier optimization decisions; re-measure after every runtime upgrade (ties to DG-04).

## JV-06: LMAX: mechanical sympathy and the Disruptor
- Source: [The LMAX Architecture, Martin Fowler](https://martinfowler.com/articles/lmax.html) (primary); [LMAX Disruptor: High performance alternative to bounded queues for exchanging data between concurrent threads](https://lmax-exchange.github.io/disruptor/disruptor.html) (primary paper)
- Context: LMAX, a retail financial exchange built on the JVM.
- Problem: Conventional designs (queues, locks, databases in the critical path) could not reach the required throughput and latency.
- Change: Keep business logic single-threaded and in-memory, and replace bounded queues with the Disruptor ring buffer: pre-allocated entries, sequence counters, cache-friendly access.
- Measured result: On the order of six million orders per second processed on a single thread (figures in the article and paper).
- Transferable rule: The fastest concurrency design is often less concurrency in the hot path: one cache-friendly thread with wait-free handoff beats a maze of queues and locks.

## JV-07: G1 vs ZGC vs Shenandoah on production pauses
- Source: [G1 vs ZGC vs Shenandoah: 847 production GC pauses compared](https://blog.stackademic.com/g1-zgc-or-shenandoah-a-production-comparison-after-6-months-of-pain-1-2c0b0c04962e) (secondary)
- Context: Practitioner comparison across six months of production pause data.
- Problem: Choosing a low-pause collector without production evidence.
- Change: Systematic comparison of pause distributions (not averages) across the three collectors.
- Measured result: Collector-dependent pause profiles across 847 production pauses; details in the write-up.
- Transferable rule: Judge GC collectors by tail pause distributions from your own workload (ties to JV-01, JV-04), never by defaults or vendor claims; averages hide exactly what latency-sensitive services care about.

## JV-08: Virtual threads two years in: production war stories
- Source: [Virtual Threads Two Years In: Production War Stories, the Pinning Edge Cases, and What JDK 25 Fixed](https://www.javacodegeeks.com/2026/05/virtual-threads-two-years-in-production-war-stories-the-pinning-edge-cases-and-what-jdk-25-fixed.html) (secondary); counterpoint: [Our Java 21 Virtual Threads Handled 100,000 Requests. Production Collapsed at 8,000](https://medium.com/javarevisited/our-java-21-virtual-threads-handled-100-000-requests-production-collapsed-at-8-000-5f28c61c37de) (secondary)
- Context: Follow-up to JV-02/JV-05: what happened after wide industry adoption.
- Problem: Virtual threads change throughput characteristics but introduce new failure modes (pinning edge cases, pool sizing assumptions, CPU-bound workloads).
- Change: Accumulated production experience across many teams, plus fixes landing in JDK 25.
- Measured result: War-story level: where virtual threads delivered, where they collapsed, and which fixes resolved the rest; figures in the posts.
- Transferable rule: New concurrency primitives need an adoption maturity curve; budget for the second year of production lessons before declaring a migration done.

## JV-09: The original pauseless GC (Azul)
- Source: [The Pauseless GC Algorithm, Click, Tene and Wolf, USENIX VEE 2005](https://www.usenix.org/legacy/events/vee05/full_papers/p46-click.pdf) (primary paper); interview: [Azul's Pauseless Garbage Collector, artima](https://www.artima.com/articles/azuls-pauseless-garbage-collector) (primary)
- Context: Azul Systems' custom hardware and JVM, running large transactional workloads.
- Problem: Stop-the-world GC pauses made pause-time SLAs impossible on big heaps, whatever the tuning.
- Change: A concurrent, mostly-pauseless collector with read barriers (the algorithm behind Zing; intellectual ancestor of modern low-pause collectors like ZGC, cf. JV-01).
- Measured result: Bound, small pause times decoupled from heap size (figures in the paper).
- Transferable rule: When pauses, not throughput, are the SLA, the fix is architectural (concurrent collection with barriers), not tuning; this paper is the root of the pauseless-collector family that JV-01 and JV-07 measure in production.

## JV-10: Generational ZGC on Amazon EMR HBase
- Source: [Improve Amazon EMR HBase availability and tail latency using generational ZGC, AWS Big Data Blog](https://aws.amazon.com/blogs/big-data/improve-amazon-emr-hbase-availability-and-tail-latency-using-generational-zgc/) (primary)
- Context: HBase regionservers on EMR, large heaps, production Java.
- Problem: GC pauses hit availability and tail latency on HBase workloads.
- Change: Enable generational ZGC on the JVM for regionservers, with measured before/after on availability and tail latencies.
- Measured result: Improved availability and tail-latency metrics (figures in the post).
- Transferable rule: Collector changes are a database-infra lever too, not just an app-server one; the same JV-01 playbook applies to stateful systems where pauses cause failovers.

## JV-11: Netflix's Java evolution: records + pattern matching in the Java 21 rollout
- Source: [Evolution of Java Usage at Netflix, ByteByteGo (write-up of Netflix's platform talks)](https://blog.bytebytego.com/p/evolution-of-java-usage-at-netflix) (secondary, summarizing first-party talks)
- Context: Every backend application at Netflix is Java; thousands of microservices; the stack moved through Groovy BFFs and RxJava to modern Java.
- Problem: A homegrown Guice-based stack and device-specific Groovy backends-for-frontends accumulated maintenance cost and diverged from the open-source community the company depends on.
- Change: Standardized on Spring Boot (completely replacing the homegrown Guice stack), and rolled out Java 21 across services, adopting virtual threads for thread-per-request scaling, the updated ZGC, and data-oriented programming with records and pattern matching.
- Measured result: Adoption-level: the write-up records the stack decisions rather than benchmarks; the Java 8-to-17-to-21 upgrade path is described as progressively easier (see JV-02/JV-05/JV-08 for the virtual-threads measurements themselves).
- Transferable rule: For DP-JV-4, records won as the data-carrier form at Netflix scale specifically in combination with sealed hierarchies and pattern matching - the algebraic-data-type style, not as a Lombok replacement one class at a time; and platform standardization (Spring Boot) was justified by community leverage, "highly aligned, loosely coupled".
- When not to apply: Teams mid-migration should sequence upgrades (17 then 21) as Netflix did, rather than jumping the whole stack at once.


## JV-12: String concatenation under the hood: JEP 280's invokedynamic and its tuning history
- Source: [Re-thinking concatenation, Claes Redestad (OpenJDK, JVM_LS 2024)](https://cl4es.github.io/presentations/jvmls2024/draft.html) (primary, OpenJDK performance team)
- Context: Since JDK 9 (JEP 280), javac no longer emits StringBuilder chains for + concatenation; it emits invokedynamic calls to StringConcatFactory, letting the JDK choose the strategy at runtime.
- Problem: The JDK 8 bytecode baked the StringBuilder strategy into every call site, so the JDK could never improve concatenation without recompiling the world.
- Change: Indified concat: the call site bootstraps to a MethodHandle expression tree (mixers, prependers, newArray) that can be re-optimized per JDK release. The talk walks the bytecode before/after, the combinator construction, and the successive tuning rounds - including a JDK 12 change binding fewer method handles into the root handle.
- Measured result: The JDK 12 retune alone posted 10ms faster out of 131ms on a startup test; later strategy work shows "more substantial tests taking 60-70% less time" in startup tests; a few microbenchmarks regress where the implementation falls back to spinning bytecode with the simple StringBuilder strategy.
- Transferable rule: For DP-JV-2, the old wisdom is inverted by measurement: today's + is not a StringBuilder in disguise - it is a runtime-optimized operation, so write + for readability and reserve StringBuilder for genuinely long build-up loops where the algorithm controls the buffer (and re-verify after major JDK upgrades).
- When not to apply: Code pinned to old JDK behavior via -XDstringConcat=inline retains the old bytecode; benchmarks from the JDK 8 era do not describe modern JVMs.
## JV-13: The quadratic string trap measured: one reused StringBuilder vs + in an accumulation loop
- Source: [Efficient code vs String concatenation: solve this Java snippet, Dmitry Chuyko (BellSoft)](https://bell-sw.com/announcements/2021/06/25/efficient-code-vs-string-concatenation-solve-this-java-snippet/) (primary measurement, JMH code in the post)
- Context: JMH benchmark on JDK 16 (Liberica), javac target 16, comparing three accumulation-loop shapes at n=100 and n=400 iterations: a plain string chain with +, a StringBuilder re-created every iteration, and one StringBuilder created outside the loop and appended inside.
- Problem: strings are immutable, so an accumulation loop that extends a string re-copies the whole existing prefix every iteration; the copied characters grow as the arithmetic series (n^2-n)/2, i.e. quadratically in n.
- Change: none by itself - this is the measurement that separates the surviving part of the StringBuilder folklore (accumulation loops) from the part JEP 280 retired (small + expressions, case JV-12).
- Measured result: at n=100, operations/s: chain 940,733, per-iteration builder 867,987, reused builder 4,937,177 (5.2x over the chain). At n=400: chain 128,595, reused builder 1,403,760 (11x). The chain slowed 7.3x when n grew 4x, close to the quadratic prediction once additive per-iteration costs and the JVM's optimized array copying are counted.
- Transferable rule: in any loop whose output string grows with n, create one StringBuilder outside the loop and append inside; the reused builder wins twice over, once on copying (linear vs quadratic) and once on allocation rate (one growing buffer instead of two objects per iteration, JV-03).
- When not to apply: a one-shot concatenation of a few parts; modern + is runtime-optimized and the readable default (case JV-12), and a per-iteration builder is not an upgrade over it.

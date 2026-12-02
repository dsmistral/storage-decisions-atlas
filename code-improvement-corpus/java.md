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

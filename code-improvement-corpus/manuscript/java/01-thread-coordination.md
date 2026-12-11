---
title: "Coordinating threads: synchronized vs ReentrantLock vs atomics vs virtual threads"
number: 1
objectives:
  - match each coordination tool to the contention shape it is built for
  - explain what virtual threads changed, and what pinning broke
  - know when the fastest design is less concurrency, not better locks
---

# Coordinating threads: synchronized vs ReentrantLock vs atomics vs virtual threads

*Decision point:* **DP-JV-1**.

## Hook

Your service is network-IO-heavy and throughput-capped by a thread pool of a
few hundred platform threads. Netflix hit exactly this and adopted virtual
threads in their Java 21 migration (case JV-02), and then spent the
aftermath debugging surprising behavior from *pinning*, because their
virtual threads blocked inside `synchronized` blocks. Meanwhile, one of the
highest-throughput exchange systems ever built (LMAX) reached on the order
of six million orders per second by removing locks and queues from the hot
path entirely, running the business logic on a single thread (case JV-06).

Two opposite directions, both measured. The choice is a cost-model
decision, and the cost models changed twice in three years.

## The ways

**synchronized** - the monitor, built in, simple:

```java
class Counter {
    private long n;
    synchronized void inc() { n++; }     // one lock per object, auto-release
}
```

**ReentrantLock** - explicit, with tryLock, fairness, interruptibility:

```java
private final ReentrantLock lock = new ReentrantLock();

void transfer(Account from, Account to, long amt) {
    if (!lock.tryLock(50, TimeUnit.MILLISECONDS))   // give up, don't deadlock
        throw new TransferTimeout();
    try { from.debit(amt); to.credit(amt); }
    finally { lock.unlock(); }
}
```

**Atomics** - lock-free, single variable:

```java
private final AtomicLong n = new AtomicLong();
void inc() { n.incrementAndGet(); }      // CAS loop, no lock at all
// LongAdder: same idea, strips split under heavy contention
```

**Concurrent collections** - the contention already handled:

```java
Map<K, V> m = new ConcurrentHashMap<>(); // per-bucket locking inside
```

**Virtual threads** - blocking becomes cheap:

```java
try (var exec = Executors.newVirtualThreadPerTaskExecutor()) {
    for (Request r : requests)
        exec.submit(() -> handle(r));    // millions of tasks, not hundreds
}
```

**No locks at all** - the LMAX shape: one thread owns the state, others
hand off via a ring buffer (the Disruptor).

## Why they differ

**Threads cost stack memory, and that sets your carrying capacity.** Every
platform thread reserves its own stack, so the number of concurrent threads
you can afford is roughly

$$ N_{\text{threads}} \approx \frac{\text{memory budget}}{s_{\text{stack}}}, $$

and $s_{\text{stack}}$ for a platform thread is orders of magnitude larger
than for a virtual thread, whose stack lives on the heap and shrinks to
what it uses. That single line explains what virtual threads changed: when
threads cost kilobytes instead of the platform default, *blocking* stops
being expensive, and thread-per-request scales to millions of tasks
(cases JV-02, JV-05).

**But virtual threads changed one lock's behavior along the way.** Early
on, a virtual thread that blocked inside a `synchronized` block was
*pinned* to its carrier platform thread, quietly reintroducing the old cost
model at the worst places. Netflix profiled for exactly this (JV-02); JDK
24 removed the `synchronized` pinning (JV-05); and the second production
year surfaced further edge cases that JDK 25 fixed (JV-08). The lesson is
not "avoid synchronized": it is that a runtime upgrade rewrites your cost
model under you, so re-measure after every one.

**The tools differ in what contention shape they absorb.** `synchronized`
is the simplest correct tool for short critical sections with an
auto-released monitor. `ReentrantLock` buys the features the monitor lacks:
timeout (`tryLock`), fairness, interruptibility. Atomics dissolve the lock
entirely when the shared state is one variable, replacing it with a CAS
loop. `ConcurrentHashMap` absorbs per-bucket contention so you never write
it. Picking a heavier tool than the shape needs costs performance; picking
a lighter one than the shape needs costs correctness.

**And sometimes the winning move is no concurrency in the hot path.** LMAX
kept all business logic single-threaded and in-memory, and replaced bounded
queues with a pre-allocated ring buffer: cache-friendly, wait-free handoff
between the few remaining threads. On the order of six million orders per
second on one thread (case JV-06). Locks coordinate *concurrent* access;
the cheapest access to coordinate is the one that doesn't happen.

![Three concurrency cost models: platform threads pay their stack size per thread and cap the pool; virtual threads shrink the stack and make blocking cheap, with the pinning caveat around synchronized on older JDKs; the LMAX shape removes the shared hot path so almost nothing needs coordinating.](assets/fig-01-concurrency-cost-models.svg)

## Decision rule

- Short critical section, no special needs → **synchronized**.
- Need timeout, fairness, or interruptible acquisition → **ReentrantLock**.
- Shared state is a single variable → **atomics** (`AtomicLong`,
  `LongAdder`, ...).
- Shared structure is a known pattern → **concurrent collections** first.
- Many tasks that block on IO → **virtual threads**, then profile for
  pinning (JV-02) and re-check on every JDK upgrade (JV-05, JV-08).
- Extreme hot-path throughput → **question the concurrency itself** (JV-06):
  single owner + wait-free handoff beats a maze of locks.

## From the field

- **JV-02**: Netflix's Java 21 adoption: real CPU savings in IO-heavy
  services, plus a documented pinning hunt. The win was real but not free.
- **JV-05**: JDK 24 removed `synchronized` pinning; an optimization decision
  made in 2023 was invalidated by the platform in 2025.
- **JV-08**: two production years of virtual threads: where they delivered,
  where they collapsed, what JDK 25 fixed. Budget the second year.
- **JV-06**: LMAX: six million orders per second, single-threaded hot path,
  Disruptor ring buffer. Mechanical sympathy beats lock tuning.

## Checks

1. A virtual-thread service still caps out after the JDK 24 upgrade. Name
   two things to profile before blaming the runtime (think JV-02, JV-08).
2. You need "acquire the lock or give up after 50 ms". Why is
   `synchronized` structurally unable to express this, and which tool
   expresses it?
3. A counter incremented millions of times per second by 64 threads: why is
   `AtomicLong` the wrong first answer compared to `LongAdder`, and what
   does the difference cost?
4. Case JV-06 removed locks from the hot path instead of tuning them.
   Describe the design in one sentence and name its main constraint.

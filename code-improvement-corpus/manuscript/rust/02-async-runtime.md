---
title: "Choosing an async runtime: Tokio vs smol vs Embassy vs threads"
number: 2
objectives:
  - explain what an async runtime is and what it charges per task
  - choose a runtime from workload and target, not from popularity alone
  - audit for the blocking calls that quietly poison an executor
---

# Choosing an async runtime

*Decision point:* **DP-RS-3**.

## Hook

In 2019 the Tokio team rewrote their scheduler and got about **10x** on
the affected benchmarks (case RS-12). No language change, no new APIs:
the same futures ran through a different scheduler design. The lesson is
the chapter's premise: when tasks are small, the runtime's per-task
overhead *is* your program. `async fn` marks where the costs are decided,
and the runtime you pick decides them.

So the question "which async runtime?" is really three questions: what
are you running (many tiny tasks or few large ones), where (a server with
64 cores or a microcontroller with 64 KB of RAM), and what does your
ecosystem expect. The corpus has measured answers for each.

## The ways

**OS threads, no runtime** - the baseline that needs no decision:

```rust
fn handle(socket: TcpStream) {
    std::thread::spawn(move || {
        // one OS thread per connection: simple, and the kernel schedules
    });
}
```

**Tokio** - the industry default: multi-threaded work-stealing executor,
timers, timers' networking, and the ecosystem around it:

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let listener = TcpListener::bind("0.0.0.0:8080").await?;
    loop {
        let (socket, _) = listener.accept().await?;
        tokio::spawn(handle(socket));   // cheap task, expensive spawn thread
    }
}
```

**smol / async-std** - minimal, composable executors: smaller surface,
easier to embed, and interoperable through the shared `Future` trait.

**Embassy** - `no_std` async for microcontrollers: executors that poll
futures directly on hardware interrupts, no allocator required:

```rust
#[embassy_executor::task]
async fn blink(pin: Output<'static>) {
    loop {
        pin.set_high(); Timer::after_millis(300).await;
        pin.set_low();  Timer::after_millis(300).await;
    }
}
```

**Runtime-agnostic library** - write the library against bare `Future`s
and let the caller bring the executor (or gate Tokio behind a feature
flag).

## Why they differ

**What a runtime is.** `async fn` compiles to a state machine; a future
does nothing until polled. A runtime is three pieces: an *executor*
(the polling scheduler), a *reactor* (waking tasks when I/O completes),
and *timers*. Threads come with all three from the OS; an async runtime
re-implements them in user space, trading per-task cost for control over
it.

**The per-task cost is the product.** For $N$ tasks:

$$ T(N) \;=\; N\,(C_{\text{work}} + C_{\text{sched}}), \qquad \text{so the runtime only matters when } C_{\text{work}} \text{ is small} $${#eq-task-cost}

Tokio's original work-stealing scheduler lost to stealing itself: tasks
hopped threads, atomics were contended, wake-ups were wasted (case
RS-12). The redesign moved to per-core local run queues with a backup
injector and added a LIFO slot for message-passing wake-ups, so the
common case is a cache-local handoff instead of a cross-thread steal.
That is mechanical sympathy (the LMAX lesson, case JV-06) applied to a
scheduler, and it cut $C_{\text{sched}}$ by roughly an order of
magnitude. Equation @eq-task-cost explains the 10x: for small tasks,
$C_{\text{sched}}$ was comparable to $C_{\text{work}}$, so removing most
of it showed up almost linearly.

![The two scheduler designs. Left: one global queue that every worker steals from, contended and cache-cold. Right: per-core local queues with a LIFO slot for message-passing wake-ups and a backup injector; the common handoff is cache-local.](assets/fig-02-runtime-schedulers.svg)

**Blocking calls poison the executor.** An async task that blocks (a
file read, a hash, a mutex held across an await) is a work item that
never yields, and on a shared executor it stalls every task queued
behind it on that worker. Case RS-16's production catalog is exactly
this audit: runtime sizing (worker counts, blocking pools), hunting
accidental blocking calls, and verifying with tracing. The runtime does
not protect you from your own blocking; the JVM's virtual-threads story
(cases JV-01, JV-02) is the same lesson in a different runtime.

**The embedded end removes the assumptions.** Embassy (case RS-17)
polls futures directly from interrupt handlers: no heap, no threads, no
dynamic allocation, and stable-Rust support made it a production option
rather than a nightly experiment (closing the blocker case RS-15
documented). On a microcontroller, @eq-task-cost's terms are measured in
microseconds and kilobytes, and "just use Tokio" is not an answer.

## Decision rule

- **Networked services**: Tokio. Not because its executor is uniquely
  fast, but because the ecosystem (hyper, tonic, axum, reqwest) assumes
  it, and case RS-16 shows the operational knowledge is written down.
- **Libraries**: stay runtime-agnostic where possible; expose Tokio
  support behind a feature flag. Your dependency's runtime choice should
  not be contagious.
- **Small composable tools, or an executor you want to embed**: smol or
  async-std. The `Future` trait keeps the door open in both directions.
- **Embedded / `no_std`**: Embassy (case RS-17), with RTIC as the
  interrupt-centric alternative.
- **Few, long-running, CPU-heavy jobs**: threads. Async parallelizes
  *waiting*; it does not make compute faster, and CPU-bound work on an
  async executor is the blocking problem wearing a disguise.
- **Wherever you land**: audit for blocking (case RS-16), size the
  runtime to the workload, and verify with tracing instead of
  assumptions.

## From the field

- **RS-12** (primary): the Tokio scheduler redesign: per-core queues,
  LIFO slot, fewer atomics; about 10x on affected benchmarks. Proof that
  the runtime is a performance component with internals that matter.
- **RS-16** (secondary): the production tuning catalog: worker counts,
  blocking pools, blocking-call audits, tracing. Async runtimes need
  production tuning like JVMs do (cf. JV-03).
- **RS-17** (primary): Embassy's HALs on stable Rust: the ecosystem
  blocker (nightly-only) removed, making embedded async a production
  path.
- **RS-15** (primary): embedded Rust in production surveys: what works,
  what tooling still lacks, and where it beats C on small hardware.
- Cross-reference: **JV-01/JV-02** are the JVM's answer to the same
  problem (virtual threads: cheap blocking without a new programming
  model), and **JV-06** is the mechanical-sympathy source behind
  RS-12's design.

## Checks

1. A proxy handles 200,000 concurrent connections, each mostly waiting
   on the network with microseconds of work. Using @eq-task-cost,
   explain why the scheduler's design dominates here and why the same
   argument fails for a video encoder.
2. Your library works on Tokio but a smol-based user wants it. What does
   the `Future` trait guarantee, and what does the runtime choice still
   decide?
3. A handler calls `std::fs::read` inside an async task. What breaks,
   which rung of case RS-16's catalog catches it, and what is the fix?
4. Why did Embassy's stable-Rust release (case RS-17) matter more for
   adoption than any performance number? Connect it to the migration
   pattern in guide DG-10.

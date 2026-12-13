---
title: "The allocation/GC ladder: from reducing garbage to leaving GC behind"
number: 2
objectives:
  - separate the two costs of garbage collection: the throughput fraction and the pause tail
  - run the four-rung ladder in order and stop where the measurements say to stop
  - explain what Instagram's disabled GC, Twitter's doctrine, Netflix's ZGC, and Discord's rewrite each prove
---

# The allocation/GC ladder

*Decision guides:* **DG-02, DG-06**.

## Hook

The most counterintuitive sentence in this corpus: Instagram, running one
of the world's largest Django deployments, **disabled the garbage
collector in production** (case PY-01). Not tuned it down. Turned it off,
deliberately leaking reference cycles, and saved a double-digit
percentage of CPU, worth roughly 10 percent of infrastructure cost.

The second-most counterintuitive: three years later, they turned it back
on. Both decisions were correct, and the GC did not change. What changed
was which rung of the ladder they were standing on. This chapter is that
ladder (guide DG-02): four ways to reduce what garbage collection costs
you, ordered by how much of your system you have to touch, and why most
teams should stop climbing after the second rung.

## The ways

**Rung 1: allocate less.** The cheapest intervention is not creating the
garbage:

```java
// churn: a new buffer per message
byte[] buf = new byte[message.size()];
// reuse: one buffer, refilled per message
buf.clear();
```

Twitter's fleet-wide doctrine (case JV-03): most JVM tuning wins come
from reducing the allocation rate, not from collector flags.

**Rung 2: reshape layout and lifetime.** Same logic, deeper cut: change
what objects are and how long they live. Instagram pinned one object per
GC-tracked class so copy-on-write pages stopped being copied after fork
(PY-01); Python's `__slots__` removes per-instance dicts (case PY-04);
object pooling turns per-message buffers into reusable ones.

**Rung 3: tune or replace the collector.** Keep the workload, change the
collection strategy: heap sizing, generation sizes, or a different
collector. Netflix moved latency-sensitive services to generational ZGC
and kept pauses low and stable regardless of heap size (case JV-01).

**Rung 4: leave GC behind.** For the rare service where no collector's
pause profile fits the requirement, the language changes: Discord rewrote
its ReadStates service from Go to Rust (case RS-01).

## Why they differ

The folklore treats "GC cost" as one number. It is two, and the ladder's
rungs attack different ones.

**The throughput fraction.** A minor collection costs a roughly fixed
$C_{\text{cycle}}$ (scan roots, copy survivors) and is triggered once
about every $G$ bytes allocated, where $G$ is the young generation's
size. At allocation rate $A$:

$$ f_{\text{GC}} \;=\; \frac{C_{\text{cycle}}}{G/A} \;=\; \frac{A \cdot C_{\text{cycle}}}{G} $${#eq-gc-budget}

Equation @eq-gc-budget is Twitter's doctrine in one line: the GC's share
of CPU is *proportional to the allocation rate*. Halve the garbage and
you halve the collection work, before touching a single flag. Rung 1
scales $A$ down; rung 2 reshapes what survives (changing scan and copy
costs); rung 3 raises $G$ or lowers $C_{\text{cycle}}$ (concurrent,
regional, generational collectors all attack $C_{\text{cycle}}$ and the
pause structure).

**The pause tail is a different axis.** $f_{\text{GC}}$ says nothing
about *when* the collections land or how long each pause is, and that is
what latency-critical services feel. Discord's Go service (case RS-01)
was not spending an outrageous fraction of CPU on GC; its collector ran
on a schedule, about every two minutes, so spikes arrived exactly when
traffic peaked. No amount of allocation reduction moves a scheduled
event. Collector choice (rung 3) moves pause structure; leaving GC behind
(rung 4) deletes it.

**Why the rungs are ordered by cost.** Rung 1 is a diff review. Rung 2
is a refactor. Rung 3 is an ops change with fleet-wide blast radius (and
JV-01 shows it is genuinely worth it when pauses are the problem). Rung
4 is the rewrite decision of chapter 01, gated by the structural-limit
standard: no collector's pause profile meets the requirement. The
intervention cost rises monotonically, while @eq-gc-budget says most of
the *fraction* win is available at rung 1. Hence DG-02's closing rule:
most teams should stop at rungs 1 and 2.

**Why Instagram is on both sides.** Disabling the collector set
$f_{\text{GC}}$ to zero, and for a fork-heavy web service whose cyclic
GC's gen-0 sweeps were touching every object (breaking copy-on-write),
the trade of leaking some cycles was measured, deliberate, and reversible.
When the workload later changed, re-enabling and re-tuning was rung 3
thinking on a service that had already spent years at rungs 1 and 2. The
ladder is not a one-way street; it is a position you re-derive from
measurements.

![The four-rung ladder. Each rung attacks a different term of the GC cost model, and the cost of intervention rises with the rung; the measured headline of each corpus case is on the rung it proves.](assets/fig-02-gc-ladder.svg)

## Decision rule

Measure first (guide DG-06: GC logs, allocation profiles), then climb:

- **Rung 1 by default.** If GC is a visible cost, find the allocation
  hot spots and remove the churn. It is proportional (see
  @eq-gc-budget), reviewable, and reversible.
- **Rung 2 when the survivors are the cost.** Large or misshapen object
  graphs make each cycle expensive; reshape them.
- **Rung 3 when the tail is the problem, not the fraction.** If pauses,
  not CPU share, break the latency budget, change the collector or its
  configuration (case JV-01). This is a measured, first-order decision
  for latency-sensitive JVM services.
- **Rung 4 only with a named structural limit**, per chapter 01's gate:
  a pause profile that no collector achieves at your scale (case RS-01).
  "GC is slow" is not a structural limit; a scheduled spike colliding
  with peak traffic, measured, is.
- **Re-derive the rung when the workload changes**, as Instagram did:
  disabling the GC is a rung-2/3 hybrid move (zero the fraction, accept
  the leak), justified by fork-plus-CoW mechanics, and revisited.

## From the field

- **PY-01** (primary): Instagram disabled the cyclic GC in production,
  deliberately leaking cycles, and pinned class objects to stop
  copy-on-write copying after fork; double-digit CPU gains, roughly 10
  percent of infrastructure cost. Then re-enabled and re-tuned years
  later. Both directions correct, both measured.
- **JV-03** (primary talk + secondary notes): Twitter's doctrine:
  allocation rate and object lifetime first, collector flags second. The
  proportionality in @eq-gc-budget, learned at fleet scale.
- **JV-01** (primary): Netflix on generational ZGC: pauses low and
  stable regardless of heap size. The proof that rung 3 is a real,
  first-order lever when the tail is the problem.
- **RS-01** (primary): Discord's Go service, spikes from a GC that ran
  on a schedule; rewritten in Rust, spikes eliminated. Rung 4's only
  honest justification: the pause profile itself.
- Cross-reference: chapter 01's ladder puts this one at rungs 1-2 of the
  escalation ("allocation/runtime behavior"); **PY-04** (`__slots__`) is
  the Python volume's rung-2 case, and **CPP-08/09** show the same
  shape in C++, where the "collector" is the allocator you picked.

## Checks

1. A service spends 8 percent of CPU in GC. Using @eq-gc-budget, name
   the three levers and order them by intervention cost.
2. Discord's allocation rate was not outrageous. Why did rung 1 not fix
   its problem, and which axis of the cost model was actually broken?
3. Instagram's GC-off trade deliberately leaked memory. Sketch the
   workload property that made leaking cycles cheaper than collecting
   them, and the property that would flip the decision.
4. A teammate proposes rewriting a latency-sensitive Java service in
   Rust because "GC pauses are slow." Using the two gates from chapter
   01 and the rungs here, what must be measured before a single line of
   Rust is written?

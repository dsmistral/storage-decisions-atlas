---
title: "Rewrite or improve: the escalation ladder"
number: 1
objectives:
  - run the escalation ladder in order and state what measurement exits each rung
  - test a proposed rewrite against the structural-limit standard before approving it
  - shape any rewrite that survives as a sequence of shipped increments with a rollback path
---

# Rewrite or improve: the escalation ladder

*Decision guides:* **DG-01, DG-05, DG-07, DG-10**.

## Hook

The single biggest improvement in this corpus came from *deleting*
architecture. Prime Video ran a high-volume media pipeline as serverless
microservices, moved it to a monolith on ordinary instances, and cut
infrastructure cost by about 90 percent (case DG-05). No language changed,
no function got faster, no profiler flame was extinguished. The winning
move was one level above the code.

Meanwhile the most famous rewrite in this corpus, Discord replacing its Go
service with Rust, is usually told as "Go was slow, Rust is fast." That is
not what happened. The service was not slow; its garbage collector's pause
profile could not meet the latency requirement *at any tuning* (case
RS-01). A structural limit, not a speed number, is what justified deleting
the service and rewriting it.

The difference between those two stories is the whole chapter. "This is
slow" is the most expensive sentence in software. This chapter is about
what to do instead, in what order, and how to tell the rare case where the
rewrite is genuinely the answer.

## The ways

The options are a ladder, from cheapest to most drastic. Each rung is a
different kind of change with a different cost, and the order matters
because the rungs are not equally reversible.

**Rung 0: measure.** Every case in this corpus that ended well started
here, and every case that ended badly skipped it (guide DG-06). The
profiler is the instrument that tells you which rung you are actually on.

**Rung 1: algorithm and data structure.** The hot spot is the wrong
structure, not the wrong language:

```python
seen = set(lines)          # O(1) membership
if value in seen: ...
```

**Rung 2: allocation and runtime behavior.** The logic is right but it
feeds the garbage collector, or fights the runtime: reduce the allocation
rate first, then reshape object layout and lifetime, then tune or change
the collector (guide DG-02).

**Rung 3: localized rewrite.** The hot spot is a handful of functions;
rewrite just them. Dropbox profiled Python until the entire win sat in a
few functions, optimized those, and beat any conceivable system rewrite
(case PY-02).

**Rung 4: systemic rewrite.** A different language, framework, or
execution model replaces the component. The corpus contains exactly two
flavors of justification: the GC's pause profile could not meet latency at
any tuning (RS-01), and the proxy's *connection model*, not its speed, was
the ceiling (RS-04, Cloudflare's Pingora). Both are structural. Neither is
"the code is slow."

**Rung 5: architecture and topology.** Change what runs where and how
often it is invoked. Prime Video's 90 percent (DG-05) lives here, as does
the corollary from Chrome's networking work (CPP-05): in networked
systems, count round trips before counting instructions.

And orthogonal to all of them: **how** to execute a change, incrementally
behind a facade (the strangler fig, guide DG-07) or as a big bang (guide
DG-10, and it is not a recommendation).

## Why they differ

The rungs differ in cost because they differ in what they assume is wrong.

Rungs 0 through 2 assume the *system is right* and the *work is wrong*:
too much of it, badly shaped, or allocated badly. These changes are
reversible, reviewable, and shippable in a day. Rung 3 assumes the *code
in one place* is wrong; it costs a sprint, not a year. Rungs 4 and 5
assume the *structure* is wrong, and their cost is dominated not by the
new code but by the transition.

**Why the transition dominates: the parity race.** A rewrite starts
behind. The legacy system is not frozen; it grows at rate $g$ (features,
fixes, compliance) while the rewrite ships capability at rate $r$
starting from $P_0$ against the legacy's $L_0$:

$$ t_{\text{parity}} = \frac{L_0 - P_0}{r - g}, \qquad t_{\text{parity}} < \infty \;\Rightarrow\; r > g $${#eq-parity}

Equation @eq-parity is the quiet mathematics of DG-10's failure mode: a
big bang freezes feature work on the old system (which in practice nobody
tolerates, so $g$ stays positive), chases a moving target, and stalls
before parity. If the rewrite team cannot out-ship the ongoing growth of
the system it is replacing, @eq-parity says parity time is infinite, and
no amount of engineering talent in the new language changes the sign of
that denominator.

**The escape from the race is the strangler fig.** Instead of one parity
moment, interpose a facade in front of the old system and migrate
capability by capability behind it (guide DG-07). Each capability ships
behind the facade, with the old path as the rollback. Every successful
rewrite in this corpus was shaped this way: module-by-module safe-language
ports (RS-06, RS-07), codemod-driven migrations (JS-05), runtime upgrades
rolled out behind flags (PY-03). The big-bang version of the same projects
is the one that failed.

**Why architecture outranks code.** DG-05's 90 percent came from noticing
that a per-invocation pricing model met a high-volume, single-purpose
pipeline: a cost that multiplies call volume by unit price, invisible to
every code-level profiler. Rungs 4 and 5 compete: sometimes the rewrite is
the architecture change, and the language is a detail.

![The parity race. The legacy system keeps growing while the rewrite ships from behind; parity arrives only if the rewrite out-ships the growth. The strangler fig replaces the single parity moment with a sequence of shipped capabilities.](assets/fig-01-parity-race.svg)

## Decision rule

Take the ladder one rung at a time, with two gates.

**Gate 1: you may leave a rung only when it is exhausted and measured**
(guide DG-01). Not "we tried things"; measured. Profile before rung 1;
profile again after each rung. Most teams in the corpus found their win
two rungs below where their frustration was pointing (PY-02 is the
canonical case: the rewrite conversation died in a handful of functions).

**Gate 2: a rewrite must name its structural limit.** Not "slow" (a
number, fixable at rungs 1-3), but a thing the current structure cannot do
at any tuning: the pause profile (RS-01), the connection model (RS-04),
an architecture that cannot meet a performance budget at all (WEB-09,
Pinterest's front-end rebuild). If the justification survives the
question "what measurement shows the current structure cannot be tuned to
meet the requirement?", the rewrite may proceed.

**Then shape it incrementally.** Strangler fig, capability by capability,
each with a rollback path (guide DG-07). If no incremental path exists,
treat that as data: guide DG-10's conclusion is that the real problem is
usually the architecture, not the language, and rung 5 may be the honest
rung (DG-05).

**And check above the code first.** Before any rung, ask whether the cost
is per-unit-times-volume, a round trip, or a topology choice (DG-05,
CPP-05). The most expensive inefficiencies are invisible to profilers.

## From the field

- **DG-01** (pattern across RS-01, RS-04, PY-02, WEB-09): rewrites are
  justified by structural limits, never by "the code is slow"; the
  rule-of-thumb ladder with measured exits between rungs.
- **DG-05** (primary): Prime Video's serverless-to-monolith move, about a
  90 percent infrastructure cost cut; architecture and pricing topology
  are improvement axes that sit above every language choice.
- **DG-07** (primary, Fowler and Thoughtworks): the strangler fig:
  facade, capability-by-capability migration, delete the old code last.
  The pattern behind RS-05/06/07, JS-04/05, PY-07.
- **DG-10** (secondary, contrast with DG-07's primaries): why big bangs
  fail: feature freeze, moving target, stall before parity; and the
  incremental shapes that replaced them in this corpus.
- Cross-reference: **DG-06** (measure first) is rung 0 of every ladder in
  this volume, and **DG-02** is the allocation-level expansion of rung 2.

## Checks

1. A service is slow and a rewrite to another language is proposed. Using
   gate 2, write the one sentence of justification that would have to be
   true, and name the measurement that would establish it.
2. A rewrite team ships capability at the same rate the legacy system
   grows. What does @eq-parity predict, and which pattern changes the
   prediction?
3. Prime Video's 90 percent saving would not have shown up in a profiler.
   Why not, and which "way" in this chapter does that put above rung 4?
4. Order these by reversibility and explain the ordering: algorithm
   change, collector swap, systemic rewrite, strangler-fig migration.

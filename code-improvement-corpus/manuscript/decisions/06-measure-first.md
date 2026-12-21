---
title: "Measure first: the toolchain and the institution"
number: 6
objectives:
  - know the profiler and measurement tool for each language, and reach for it before optimizing
  - build the harness before the optimizations, because a change without a number is a hypothesis
  - institutionalize measurement so regressions are caught at merge time, not in production
---

# Measure first: the toolchain and the institution

*Decision guides:* **DG-06**, **DG-11**, **DG-09**.

## Hook

The most repeated sentence in this corpus is a confession. A Java team
profiled their app with async-profiler and titled the write-up "The
Results Were Embarrassing" (case JV-04): the guessed bottleneck was not
the real one. A Python team attached py-spy to a live FastAPI service
and found the latency was not where request logs pointed (case PY-10).
A game developer spent a month optimizing without a measurement setup,
then three days building a frame-time harness - and the harness yielded
more FPS than the month of code (case CPP-12).

This chapter is the method behind every case in the corpus. It has two
halves: the toolchain (which profiler, which number, per language), and
the institution (how measurement stops being a heroic act and becomes
part of the build). The first finds the real bottleneck; the second
keeps it found.

## The ways

**The per-language toolchain** (DG-06):

- Python: cProfile and py-spy for hot spots, tracemalloc for memory,
  pyperformance for runtime upgrades (cases PY-02, PY-10, PY-03).
- C/C++: perf with flame graphs, sanitizer builds, fuzzers, and BOLT
  profiles from production (cases C-02, CPP-02).
- JavaScript: DevTools performance panel, `--trace-deopt` for optimizer
  failures, Lighthouse plus field Core Web Vitals (case JS-01).
- Java: async-profiler, GC logs, JFR (cases JV-04, JV-01).
- Rust: perf, allocation counters, heap profilers (case RS-02).
- Web: field Core Web Vitals as the source of truth; lab tools for
  debugging only (cases WEB-01, WEB-02).

**Ad-hoc measurement** - profile when something hurts. It works, once,
and only if someone cares enough to do it.

**The tracking institution** (DG-11) - a fixed benchmark suite of
real-world workloads, an always-on runner, and a rule that regressions
block merges. Rust's compiler team runs this publicly: every proposed
compiler change is benchmarked on real crates before merge, the data is
public, and performance is tracked as a community-level priority.

**Automated optimization from real profiles** (DG-09) - the institution
pointed at speed itself: Canonical measured PGO wins for Ubuntu
packages, and Uber wired PGO into automated builds so every Go
microservice is optimized from production profiles with near-zero code
risk.

## Why they differ

**The profiler replaces the guess.** Across the corpus the guessed
bottleneck is repeatedly not the real one: serialization, logging, lock
convoys, an unindexed query - things intuition ranks last (cases JV-04,
PY-10). Dropbox's rule for Python (case PY-02) is the same finding in
optimization form: the win usually lives in a handful of hot functions,
and profiling is how you learn which. The method is itself the
improvement, which is why DG-06 lists a toolchain rather than tips.

**The harness comes before the optimizations.** CPP-12's result has the
corpus's sharpest ratio: three days of deterministic scenarios and
per-system timings beat a month of unplanned optimizing, because
without a harness every "improvement" is an anecdote that may not
reproduce. This is chapter 01's measure-first rung stated as an
investment rule: the harness is the optimization.

**The institution is what compounds.** Measurement that depends on
someone's memory decays; measurement wired into the build compounds.
As a model, over $n$ shipped changes with per-change performance
effects $g_i$ (gains) and $\rho_i$ (regressions):

$$ P_{\text{shipped}}(n) \;=\; P_0 + \sum_{i=1}^{n} g_i \;-\; \sum_{i=1}^{n} \rho_i, \qquad \text{the gate's job: catch } \rho_i \text{ at merge} $${#eq-perf-drift}

Without a gate, regressions ship silently and the second sum grows
until it eats the first - DG-11's "without it, optimizations decay; with
it, improvement compounds". With a gate, each $\rho_i$ is caught where
it costs minutes (a failed check on a merge request) instead of where
it costs users. The gate also disciplines the gains: a change must show
its number to merge, which is exactly how PY-03's runtime upgrades,
CPP-01's PGO, and WEB-01's A/B tests were conducted. @eq-perf-drift is
the reason "a proposed improvement without a before/after number is a
hypothesis, not a case" is DG-06's rule and not a slogan.

**Automation turns measurement into optimization.** DG-09 is the
institution aimed at speed itself: once profile collection is
automated, profile-guided optimization stops being a one-off experiment
and becomes a standing, fleet-wide program - Canonical's package builds,
Uber's Go microservices. The same profiles that catch regressions can
drive the compiler.

![Left: the per-language toolchain, one trusted number per platform, from py-spy on live services to field Core Web Vitals on the web. Right: the institution, a fixed benchmark suite on an always-on runner with regressions blocking merges, so the shipped-performance line compounds instead of decaying.](assets/fig-06-measure-first.svg)

## Decision rule

- **Before optimizing anything, profile**: a sampling profiler attached
  to the live system is the lowest-friction start (cases PY-10, JV-04).
- **Trust field data over lab data for user-facing performance**: Core
  Web Vitals from real users is the source of truth; lab tools debug
  (cases WEB-01, WEB-02).
- **Build the harness before the campaign**: fixed scenarios,
  deterministic inputs, per-step timings; then optimize against it
  (case CPP-12).
- **Institutionalize**: fixed suite, always-on runner, regressions block
  merges (DG-11). Without it, wins decay; the choice is not whether to
  pay, it is whether to pay once in infrastructure or forever in decay.
- **Automate the optimization where profiles already flow** (DG-09):
  PGO from production profiles is a standing program, not an experiment.

## From the field

- **DG-06** (method guide): the per-language toolchain this chapter
  summarizes; every measured case in the corpus cites one of these tools.
- **DG-11** (primary + secondary): rustc-perf as the model institution -
  public data, real crates, regressions caught before merge; the 2025
  survey shows it as a standing community priority.
- **DG-09** (primary): Canonical and Uber turning PGO into automated,
  fleet-wide programs.
- **PY-02, PY-10, JV-04, CPP-12** (field cases): the guessed bottleneck
  is not the real one, and the harness out-earns the optimizations.
- **PY-03, WEB-01, WEB-02** (primary): measurements as decision inputs -
  runtime upgrades guided by suites, and A/B-tested wins worth real
  revenue.
- Cross-reference: this chapter is the ground floor of all the others;
  chapters 02 through 05 are ladders you can only climb from a number.

## Checks

1. Using @eq-perf-drift, explain what happens to $P_{shipped}(n)$ over a
   year of merges with no benchmark gate, even if every change is
   intended as an optimization (DG-11).
2. Case CPP-12's three days of harness beat a month of optimizing. What
   exactly was the harness measuring, and why did unplanned changes fail
   without it?
3. Case JV-04's title contains "embarrassing". What does the recurring
   gap between the guessed bottleneck and the real one imply about
   code-review as a performance tool (DG-06)?
4. DG-09 describes PGO driven by automated profile collection. Why does
   this only work as part of the institution (DG-11) rather than as a
   one-off experiment?

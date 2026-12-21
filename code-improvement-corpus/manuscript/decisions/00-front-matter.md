---
title: "The Decisions Volume"
number: 0
description: "The cross-cutting decisions: which way and when, proven across languages."
---

# The Decisions Volume

The language volumes settle choices *inside* one language. This volume
settles the choices that span them: rewrite or improve, cache or
recompute, monolith or services, and the methods (measuring, tracking,
migrating) that every language borrows. Each chapter keys to one or more
DG-* decision guides from the corpus (`decision-guides.md`) rather than a
single DP-* point, because these decisions are exactly the ones that do
not belong to a language.

## Who this is for

Working programmers and their leads: anyone who has to choose a direction
whose cost is measured in months, and wants the decision grounded in
measured cases instead of war-story folklore.

## How to read it

Each chapter follows the same arc:

1. **Hook** - a decision that went spectacularly right or wrong.
2. **The ways** - every option on the table, side by side.
3. **Why they differ** - the cost structure underneath.
4. **Decision rule** - which way when.
5. **From the field** - the measured real-world cases (case IDs) that prove it.
6. **Checks** - self-test questions.

Decision guides carry DG-* IDs resolved in `LEDGER.md`; the measured
cases behind them carry per-language case IDs.

## Symbols used in this volume

| Symbol | Meaning |
| --- | --- |
| $L_0$ | capability shipped by the legacy system when the rewrite starts |
| $P_0$ | capability shipped by the rewrite at its start (often 0) |
| $g$ | rate at which the legacy system keeps growing |
| $r$ | rate at which the rewrite ships capability |
| $t_{\text{parity}}$ | time until the rewrite replaces the legacy system |
| $A$ | allocation rate (bytes per second) |
| $G$ | young-generation size (bytes collected per minor cycle) |
| $C_{cycle}$ | cost of one minor collection |
| $f_{GC}$ | GC time as a fraction of runtime |
| $R$, $W$ | read and write counts across a workload |
| $C_{\text{read}}(I)$ | read cost given the index set $I$ |
| $C_{\text{idx}}$ | per-write cost added by one index |
| $C_{\text{base}}$ | per-write cost before any index |
| $h$ | cache hit rate |
| $C_{\text{rt}}$ | round-trip cost of one cache operation |
| $C_{\text{recompute}}$ | cost of computing the value without the cache |
| $C_{\text{fill}}$ | cost of writing a missed value back into the cache |
| $N_{\text{cve}}$ | vulnerabilities reaching production per year |
| $P_{\text{mem}}$ | fraction of vulnerabilities in the memory-safety class |
| $K$ | cost of one incident |
| $g_i$, $\rho_i$ | performance gain / regression shipped by change $i$ |
| $P_{\text{shipped}}(n)$ | shipped performance after $n$ changes |

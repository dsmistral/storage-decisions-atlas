---
title: "The C++ Volume"
number: 0
description: "All the ways, and which to choose when."
---

# The C++ Volume

Every capability in C++ can be done several ways, and C++ is unusual in that
some capabilities can be *removed* at build time. This volume shows all of
the ways side by side, explains why they behave differently (down to the
code the compiler emits and the locks the runtime takes), gives the decision
rule, and grounds the rule in real, measured cases from the corpus.

## Who this is for

Working programmers who know C++ syntax and want judgment: which way, when,
and why the numbers come out the way they do.

## How to read it

Each chapter follows the same arc:

1. **Hook** - a small runnable example with a problem.
2. **The ways** - every way to do the thing, side by side.
3. **Why they differ** - the machine model underneath.
4. **Decision rule** - which way when.
5. **From the field** - the measured real-world cases (case IDs) that prove it.
6. **Checks** - self-test questions.

Decision points carry DP-* IDs from the corpus inventory
(`decision-points.md`); field cases carry case IDs resolved in
`LEDGER.md`.

## Symbols used in this volume

| Symbol | Meaning |
| --- | --- |
| $N$ | number of calls in a workload |
| $p$ | probability that a call fails |
| $C_{call}$ | cost of one ordinary call |
| $C_{check}$ | cost of checking an error-value return |
| $C_{raise}$ | cost of raising and handling one failure |
| $T(N,p)$ | total runtime of a workload of $N$ calls with failure rate $p$ |
| $C_{\text{inc}}$, $C_{\text{dec}}$ | atomic increment/decrement on a shared_ptr control block, paid per copy and per destruction |

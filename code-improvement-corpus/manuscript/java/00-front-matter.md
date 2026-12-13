---
title: "The Java Volume"
number: 0
description: "All the ways, and which to choose when."
---

# The Java Volume

Every capability in Java can be done several ways. This volume shows all of
them side by side, explains why they behave differently (down to the JVM's
runtime model), gives the decision rule, and grounds the rule in real,
measured cases from the corpus.

## Who this is for

Working programmers who know Java syntax and want judgment: which way, when,
and why the numbers come out the way they do.

## How to read it

Each chapter follows the same arc:

1. **Hook** - a small runnable example with a problem.
2. **The ways** - every way to do the thing, side by side.
3. **Why they differ** - the runtime model underneath.
4. **Decision rule** - which way when.
5. **From the field** - the measured real-world cases (case IDs) that prove it.
6. **Checks** - self-test questions.

Decision points carry DP-* IDs from the corpus inventory
(`decision-points.md`); field cases carry case IDs resolved in
`LEDGER.md`.

## Symbols used in this volume

| Symbol | Meaning |
| --- | --- |
| $s_{\text{stack}}$ | memory reserved per thread for its stack |
| $n$ | iteration count of an accumulation loop |
| $c$ | per-character copy cost inside the string-building cost model |

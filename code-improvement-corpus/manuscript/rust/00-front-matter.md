successfully downloaded text file (SHA: 6423af3725add266efcf015c6f87c5de62ecb817)---
title: "The Rust Volume"
number: 0
description: "All the ways, and which to choose when."
---

# The Rust Volume

Every capability in Rust can be done several ways. This volume shows all of
them side by side, explains why they behave differently (down to the memory
layout), gives the decision rule, and grounds the rule in real, measured
cases from the corpus.

## Who this is for

Working programmers who know Rust syntax and want judgment: which way, when,
and why the numbers come out the way they do.

## How to read it

Each chapter follows the same arc:

1. **Hook** - a small runnable example with a problem.
2. **The ways** - every way to do the thing, side by side.
3. **Why they differ** - the memory layout underneath.
4. **Decision rule** - which way when.
5. **From the field** - the measured real-world cases (case IDs) that prove it.
6. **Checks** - self-test questions.

Decision points carry DP-* IDs from the corpus inventory
(`decision-points.md`); field cases carry case IDs resolved in
`LEDGER.md`.

## Symbols used in this volume

| Symbol | Meaning |
| --- | --- |
| $N$ | number of live values (strings, entries) |
| $\overline{L}$ | mean length of the strings |
| $C_{work}$ | work per async task, excluding scheduling |
| $C_{sched}$ | per-task scheduling overhead charged by the runtime |

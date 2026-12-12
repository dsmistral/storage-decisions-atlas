successfully downloaded text file (SHA: 8440bc3e3fd8de7916198d2ad98e8e9a4358b554)---
title: "The C Volume"
number: 0
description: "All the ways, and which to choose when."
---

# The C Volume

Every capability in C can be done several ways. This volume shows all of
them side by side, explains why they behave differently (down to the memory
layout and the ABI), gives the decision rule, and grounds the rule in real,
measured cases from the corpus.

## Who this is for

Working programmers who know C syntax and want judgment: which way, when,
and why the numbers come out the way they do.

## How to read it

Each chapter follows the same arc:

1. **Hook** - a small runnable example with a problem.
2. **The ways** - every way to do the thing, side by side.
3. **Why they differ** - the memory model underneath.
4. **Decision rule** - which way when.
5. **From the field** - the measured real-world cases (case IDs) that prove it.
6. **Checks** - self-test questions.

Decision points carry DP-* IDs from the corpus inventory
(`decision-points.md`); field cases carry case IDs resolved in
`LEDGER.md`.

## Symbols used in this volume

| Symbol | Meaning |
| --- | --- |
| $k$ | number of resources a function must release |
| $N$ | number of allocations in one group-lifetime span (frame, request, parse) |
| $C_{malloc}$, $C_{free}$ | cost of one heap allocation / release (lock, search, metadata) |
| $C_{bump}$, $C_{reset}$ | cost of one arena allocation / one bulk reset |

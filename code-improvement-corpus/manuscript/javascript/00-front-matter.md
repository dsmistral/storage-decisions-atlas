---
title: "The JavaScript Volume"
number: 0
description: "All the ways, and which to choose when."
---

# The JavaScript Volume

Every capability in JavaScript can be done several ways, and JavaScript
adds a twist: one thread, so most "performance" decisions are really
scheduling decisions. This volume shows all of the ways side by side,
explains why they behave differently (down to the microtask queue), gives
the decision rule, and grounds the rule in real, measured cases from the
corpus.

## Who this is for

Working programmers who know JavaScript syntax and want judgment: which
way, when, and why the numbers come out the way they do.

## How to read it

Each chapter follows the same arc:

1. **Hook** - a small runnable example with a problem.
2. **The ways** - every way to do the thing, side by side.
3. **Why they differ** - the scheduling model underneath.
4. **Decision rule** - which way when.
5. **From the field** - the measured real-world cases (case IDs) that prove it.
6. **Checks** - self-test questions.

Decision points carry DP-* IDs from the corpus inventory
(`decision-points.md`); field cases carry case IDs resolved in
`LEDGER.md`.

## Symbols used in this volume

| Symbol | Meaning |
| --- | --- |
| $N$ | number of asynchronous operations in a workload |
| $c$ | the concurrency cap: how many operations run at once |
| $T_{op}$ | duration of one operation |
| $T_{\text{wall}}$ | wall-clock time of the whole workload |
| $B_{\text{ship}}$ | bytes actually shipped to the client |
| $B_{\text{used}}$ | bytes the program's live paths execute |
| $B_{\text{dead}}$ | bytes carried along but never run |
| $s$ | size of the subtree a virtual DOM re-renders and diffs |
| $k$ | number of bindings a state change actually affects |
| $C_{\text{update}}$ | total cost of applying one state change to the DOM |

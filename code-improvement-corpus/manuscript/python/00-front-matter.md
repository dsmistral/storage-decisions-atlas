---
title: "The Python Volume"
number: 0
description: "All the ways, and which to choose when."
---

# The Python Volume

Every capability in Python can be done several ways. This volume shows all of
them side by side, explains why they behave differently (down to the interpreter
model), gives the decision rule, and grounds the rule in real, measured cases
from the corpus.

## Who this is for

Working programmers who know Python syntax and want judgment: which way, when,
and why the numbers come out the way they do.

## How to read it

Each chapter follows the same arc:

1. **Hook** - a small runnable example with a problem.
2. **The ways** - every way to do the thing, side by side.
3. **Why they differ** - the interpreter or runtime model underneath.
4. **Decision rule** - which way when.
5. **From the field** - the measured real-world cases (case IDs) that prove it.
6. **Checks** - self-test questions.

Decision points carry DP-* IDs from the corpus inventory
(`decision-points.md`); field cases carry case IDs resolved in
`LEDGER.md`.

## Symbols used in this volume

| Symbol | Meaning |
| --- | --- |
| $T_p$ | wall-clock time of the parallel portion of a program |
| $T_s$ | wall-clock time of the serial portion |
| $N$ | number of workers (processes or threads) |
| $f$ | fraction of total runtime spent in the hot function |
| $s$ | how many times faster the native version of the hot function runs |
| $S$ | overall speedup of the whole program |
| $C_{\text{call}}$ | cost of one log call: a nearly-free gate plus, only if the level is on, format + serialize + emit |
| $p$ | rate at which an operation fails (the error rate) |
| $C_{\text{raise}}$ | cost of raising and catching one exception |
| $C_{\text{check}}$ | cost of one precondition check |
| $n$ | number of items flowing through a pipeline |
| $w_k$ | per-item memory weight of pipeline stage $k$ |
| $k$ | number of call sites of an annotated function |

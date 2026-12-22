---
title: "The HTML & CSS Volume"
number: 0
description: "All the ways, and which to choose when."
---

# The HTML & CSS Volume

Every capability in HTML and CSS can be done several ways, and CSS adds a
twist of its own: the browser does the work, so most decisions are about
*what you promise the browser* (geometry, semantics, cascade order), not
about how fast your code runs. This volume shows all of the ways side by
side, explains why they behave differently (down to the layout model the
browser applies), gives the decision rule, and grounds the rule in real,
measured cases from the corpus.

## Who this is for

Working programmers who know HTML and CSS syntax and want judgment: which
way, when, and why the numbers come out the way they do.

## How to read it

Each chapter follows the same arc:

1. **Hook** - a small runnable example with a problem.
2. **The ways** - every way to do the thing, side by side.
3. **Why they differ** - the layout or cascade model underneath.
4. **Decision rule** - which way when.
5. **From the field** - the measured real-world cases (case IDs) that prove it.
6. **Checks** - self-test questions.

Decision points carry DP-* IDs from the corpus inventory
(`decision-points.md`); field cases carry case IDs resolved in
`LEDGER.md`.

## Symbols used in this volume

| Symbol | Meaning |
| --- | --- |
| $\text{CLS}$ | Cumulative Layout Shift score for a page visit |
| $\text{impact}_i$ | viewport fraction affected by shift $i$ |
| $\text{distance}_i$ | shift distance as a fraction of the viewport's largest dimension |
| $d$ | dimensionality of a layout problem: 1 (a line of items) or 2 (rows and columns) |
| $S(u)$ | rendered size as a function of the user's root font-size multiplier $u$ |
| $u$ | user root font-size multiplier (1 by default) |
| $k$ | the design size of a value, before any user preference is applied |
| $B_f(i, q)$ | bytes image $i$ costs in format $f$ at quality $q$ |
| $B_{\text{img}}$ | total shipped image bytes, the per-image measured minimum |

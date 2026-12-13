---
title: "The memory-safety ladder: process, tooling, mechanical enforcement, safe languages"
number: 5
objectives:
  - classify your own vulnerabilities before choosing a safety strategy, because the fraction is measurable
  - order the defenses from process to tooling to mechanical enforcement to language choice
  - plan safe-language adoption as coexistence with existing code, not a rewrite
---

# The memory-safety ladder

*Decision guide:* **DG-03**.

## Hook

Two of the largest codebases on earth measured the same thing about
themselves and got the same uncomfortable answer. Curl classified its
CVEs and found about half were C memory-handling mistakes (case C-01).
Microsoft's MSRC found about 70% of the CVEs it patched in a sampled
period were memory safety issues (case C-05). These are teams with
world-class review culture, and review was not moving the fraction.

Android then ran the experiment on the other side: as new code moved to
Rust, memory safety vulnerabilities fell from about 76% of Android CVEs
in 2019 to about 24% in 2024 (case RS-05). Same internet, same era,
same bug classes - a moving number. The decision this chapter frames is
which rung of defenses moves *your* number, and in what order.

## The ways

**Accept the fraction** - the default. Ship C/C++ under review culture
and hope. The measured record says the fraction stays put.

**Process hardening** - coding standards, review discipline, bounds
checking by hand. Curl's practices (case C-02) and SQLite's test regime
(case C-03: 100% MC/DC branch coverage) are the corpus's best-in-class
examples, and they work - at a cost that scales with every new line.

**Tooling in the pipeline** - sanitizers and fuzzing find what review
cannot. AddressSanitizer found hundreds of previously unknown bugs in
Chromium and other large projects (case C-10); OSS-Fuzz industrialized
the fuzzing side (case C-06).

**Mechanical enforcement** - make the bug class unrepresentable in
existing code without a rewrite. Chromium's MiraclePtr keeps freed
memory quarantined so use-after-free in protected code stops being
exploitable (case C-09); memory-safety mitigations shrink what an
individual bug can do (case C-08).

**A safe language, incrementally** - new code in Rust, existing C/C++
kept but constrained (case RS-05's Android strategy; case RS-06's
module-level ROFL rewrite at Cloudflare; case RS-09's coexistence model
in the Linux kernel).

## Why they differ

**The fraction is a measurable tax.** For $N_{cve}$ vulnerabilities
reaching production per year, the memory-safety class carries a
fraction $P_{mem}$, and each incident costs $K$:

$$ C_{\text{year}} \;=\; N_{\text{cve}} \cdot P_{\text{mem}} \cdot K $${#eq-memory-tax}

with the measured values $P_{mem} \approx 0.5$ at curl (C-01), $\approx 0.7$
at Microsoft (C-05), and 0.76 falling to 0.24 at Android (RS-05).
@eq-memory-tax does two things. It turns "is memory safety worth it?" into arithmetic:
Android's falling fraction is the top rung changing $P_{mem}$ itself,
while hardening and tooling mostly shrink $N_{cve}$ (fewer bugs reach
production) and mechanical enforcement shrinks $K$ (the bug happens but
stops being exploitable, which is exactly MiraclePtr's result, case
C-09). And it prices the anchor incident: one Heartbleed-class bug
(C-04) cost more than years of the hardening process that would have
caught it, which is DG-03's budget note in one line.

**The rungs differ in what scales with.** Process hardening scales with
lines of code and reviewers: it is curl-grade discipline, it is real,
and it must be re-paid on every change (case C-02). Tooling scales with
builds: once an ASan-and-fuzzing pipeline exists, every contributor pays
a small tax and the pipeline pays attention forever (cases C-10, C-06).
Mechanical enforcement scales with pointer types: the migration is
mechanical, then the protection is automatic on every future line
(case C-09). The safe-language rung scales with new code: Android did
not rewrite Android (case RS-05); it moved the frontier and constrained
the interior, and the fraction followed the frontier.

**Why incremental beats big-bang here.** Chapter 01's parity equation
(@eq-parity) already shows why whole-system rewrites stall; DG-03 adds
the safety-specific version. The module-level pattern - Cloudflare's
ROFL, one NGINX module at a time (case RS-06) - keeps the system
shipping while each module's risk is retired, which is why the kernel's
adoption (case RS-09) was also structured as coexistence: Rust code
moving in beside C, not instead of it. Incumbency, it turns out, is not
a permanent defense; it is a migration plan waiting to be written.

**The ladder shape is the corpus's shape.** This is the third ladder in
the volume, and the pattern is now explicit: measure first (the CVE
fraction), spend on the rung that moves the term you measured, and let
each rung make the one above cheaper. The GC ladder (chapter 02) moves
$f_{GC}$; the database ladder (chapter 03) moves $C_{read}$ and the
write-path tax; this one moves $P_{mem}$, $N_{cve}$, and $K$.

![Left: the measured vulnerability fraction, curl about 50%, Microsoft about 70%, Android falling from 76% to 24% as Rust adoption grew. Right: the ladder, process hardening, tooling in the pipeline, mechanical enforcement, safe languages for new code, each rung moving a different term of the annual cost.](assets/fig-05-safety-ladder.svg)

## Decision rule

- **Measure your fraction first**: classify your own CVEs or incident
  costs; the corpus's numbers are the prior, yours are the decision
  input (cases C-01, C-05, RS-05).
- **Tooling before process, process before hope**: an ASan build and
  fuzzing in CI find real bugs at a rate review never matches
  (cases C-10, C-06); curl-grade standards (C-02) and branch-coverage
  regimes (C-03) remain the ceiling for what process alone buys.
- **Mechanical enforcement for the classes you cannot fix by hand**:
  when a dominant bug class is structural, change what the pointer or
  the compiler does, not what the reviewer remembers (case C-09).
- **New code in a safe language, coexistence for the old**: move the
  frontier module by module (cases RS-05, RS-06, RS-09); a big-bang
  rewrite still has to pass chapter 01's parity gate.
- **Budget against the anchor incident**: when a single bug class costs
  Heartbleed money (case C-04), years of prevention are the cheap side
  of the comparison (DG-03).

## From the field

- **C-01, C-05** (primary): the measured fractions that make the tax
  concrete: about half at curl, about 70% at Microsoft.
- **RS-05, RS-06, RS-09** (primary): the top rung in production -
  Android's 76% to 24% fall, Cloudflare's module-by-module rewrite, and
  the kernel's coexistence model.
- **C-09, C-10, C-06, C-03, C-02** (primary): the middle rungs, from
  MiraclePtr's mechanical de-weaponization down to curl's discipline.
- **C-04** (primary): Heartbleed, the anchor for $K$ - the price of the
  bug class the ladder exists to retire.
- Cross-reference: chapter 01's parity equation gates the rewrite rung;
  chapters 02 and 03 are the same ladder pattern applied to allocation
  and databases.

## Checks

1. Using @eq-memory-tax, state which term each rung moves: process
   hardening, sanitizers in CI, MiraclePtr, and Android's Rust adoption.
   Which rung moves $P_{mem}$ itself?
2. A team with a 10-year-old C codebase and no sanitizer builds proposes
   a two-year Rust rewrite. Using cases C-10/C-06 and the chapter 01
   parity gate, what should be in place before the first line of Rust?
3. Case C-09 reports use-after-free stopping being exploitable in
   covered code without a rewrite. What does "de-weaponize" mean here,
   and which term of @eq-memory-tax did it change?
4. Case RS-09 calls the kernel the most conservative large C codebase in
   production. Why does its coexistence model matter more than any
   single adoption statistic in cases RS-05/RS-06?

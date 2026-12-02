# Code Improvement Corpus

Real-world, source-backed cases of software being made measurably better: faster, leaner, safer, cheaper. The raw material for a book on *how to program better* and *how to choose the best way and when*.

## Scope

Languages: Python, C, C++, JavaScript, HTML/CSS, Java, Rust.
Improvement axes: performance, memory/resource efficiency, security, reliability, cost.
Source types: engineering blogs, conference talks, official release notes, post-mortems, case studies.

## Ground rules

1. Every case cites its primary source by link. Numbers come from the source, never from memory or secondhand summaries. If a number is not in the source, the field is omitted.
2. Each case states the **problem**, the **change**, the **measured result**, and a **transferable rule**.
3. Confidence is labeled: primary (first-party engineering blog or paper) or secondary (independent write-up of a first-party talk/post).
4. Cases are additive. Never edit a case to soften its numbers; add a correction note instead.

## Files

| File | Contents |
| --- | --- |
| LEDGER.md | Index of all case IDs with one-line summaries |
| python.md | PY-01 .. PY-06 |
| c.md | C-01 .. C-05 |
| cpp.md | CPP-01 .. CPP-05 |
| javascript.md | JS-01 .. JS-03 |
| html-css.md | WEB-01 .. WEB-09 |
| java.md | JV-01 .. JV-04 |
| rust.md | RS-01 .. RS-06 |
| decision-guides.md | DG-01 .. DG-06, cross-cutting "which way and when" material |

## Entry format

```
## <ID>: <title>
- Source: [name](url) (primary/secondary)
- Context: who, what scale
- Problem:
- Change:
- Measured result:
- Transferable rule:
- When not to apply:
```

## Status

Seed set gathered 2026-12-02 (about 40 cases). The goal is exhaustiveness; the ledger tracks what exists and what to hunt for next (see the "To hunt" section in LEDGER.md).

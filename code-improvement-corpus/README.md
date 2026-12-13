successfully downloaded text file (SHA: bd51e134e0ddc2e587f669a61fe8507ec2b802bc)successfully downloaded text file (SHA: 0fb8cbccc7b4973510fee7ea041fa8105e2d520a)successfully downloaded text file (SHA: cc9123af09d7d51f91e0f4e9fded458b7698ddc5)successfully downloaded text file (SHA: 0ab824d113b80102d901075c3766a1391cf1acc9)successfully downloaded text file (SHA: 14a86e8e3b5997ff5cfca99c5517ce73b2689892)successfully downloaded text file (SHA: a2163fe78ff1a348751659d9c9a2bb23ece5e365)successfully downloaded text file (SHA: 65c633563d918b0f3ede35714fa980324c130837)# Code Improvement Corpus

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
5. Decision points may additionally carry *rationale grounding*: first-party design docs, RFCs/JEPs, or API guidelines that explain why a way exists, explicitly labeled "rationale, not measured". Rationale grounding never substitutes for a measured case when one exists or can be found.

## Files

| File | Contents |
| --- | --- |
| LEDGER.md | Index of all case IDs with one-line summaries |
| python.md | PY-01 .. PY-12 |
| c.md | C-01 .. C-12 |
| cpp.md | CPP-01 .. CPP-15 |
| javascript.md | JS-01 .. JS-12 (JS-04/05 are TypeScript cases) |
| html-css.md | WEB-01 .. WEB-28 (WEB-14/15, WEB-22, WEB-25 video/media; WEB-21 network; WEB-23, WEB-26 datasets; WEB-24 CDN; WEB-28 image pipelines) |
| java.md | JV-01 .. JV-10 |
| rust.md | RS-01 .. RS-17 |
| decision-guides.md | DG-01 .. DG-18, cross-cutting "which way and when" material (DG-12/17/18 databases, DG-14/15 caching, DG-16 Go GC) |
| decision-points.md | Per-language "all the ways and which when" inventory (80 DP-* entries), the multi-volume skeleton |
| FORMAT.md | Book format standard: Quarto + Markdown layout, chapter arc, SVG and formula rules, build.py contract |
| build.py | Build script: validates layout (frontmatter, one H1, numbering, assets, SVGs, case/DP IDs), orders chapters, renders each volume with Quarto to site/<volume>/ |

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

Seed set gathered 2026-12-02; sweeps through 2026-12-02 brought the corpus past 115 cases; targeted decision-point grounding hunts (2026-12-11) brought it past 128, each new case keyed to a thin decision point; rounds 6-19 (2026-12-11/13) brought it to 146 cases with all eight volumes under way (Python 11 chapters + front matter; C, Rust, and decisions two chapters; Java, C++, JavaScript, and HTML/CSS chapter 01 each). Book shape decided 2026-12-02: multi-volume (one volume per language, Feynman-spirited, "all the ways and which when" per capability), with decision-points.md as the per-volume skeleton. Toolchain decided 2026-12-02: Markdown chapters + Quarto book project + a Python build script (build.py); FORMAT.md is the binding standard (chapter arc, SVG and math rules, build contract).

# Book format standard (Quarto + Markdown + Python build)

This file fixes the standard for all volumes. Every volume follows it exactly so the build is mechanical.

## Source layout

```
code-improvement-corpus/
  manuscript/
    _quarto.yml            # Quarto "book" project listing chapters (per volume when split)
    python/
      00-front-matter.md   # cover text, who is this for, how to read
      01-<slug>.md         # chapters, zero-padded, ordered
      02-<slug>.md
      assets/              # volume-local figures
        fig-01-*.svg
    c/
    cpp/
    javascript/
    html-css/
    java/
    rust/
    decisions/             # cross-cutting volume from DG-01..18
  build.py                 # Python build script (md tree -> Quarto render -> html tree)
  site/                    # build output (HTML chapters, 1:1 with md tree) - generated, not committed
```

## Chapter files

- Plain Markdown files, `.md` extension, UTF-8.
- YAML frontmatter at the top of each chapter:
  ```yaml
  ---
  title: "Chapter title"
  number: 3
  objectives:
    - what the reader can do after this chapter
  ---
  ```
- Exactly one `#` H1 per chapter (the title). `##` for sections, `###` for subsections. No deeper.
- Every chapter follows the standard arc (Feynman-style):
  1. **Hook**: a small runnable example with a problem.
  2. **The ways**: all the ways to do the thing, side by side (code blocks per way).
  3. **Why they differ**: the machine/runtime model underneath, in plain language.
  4. **Decision rule**: which way when (the volume's core deliverable).
  5. **From the field**: the real-world cases (case IDs from LEDGER.md) that prove the rule.
  6. **Checks**: 2-5 self-test questions or exercises.
- Decision points are labeled with their DP-* ID from decision-points.md so chapters and the inventory stay in sync.

## Code blocks

- Fenced with the language tag (```python, ```c, ```cpp, ```js, ```html, ```css, ```java, ```rust, ```bash, ```yaml).
- Every "ways" comparison uses one fenced block per way, each preceded by a bold way-label line. No side-by-side tables of code.

## SVG standard

- Figures are standalone files: `assets/fig-NN-<slug>.svg`, referenced as `![caption](assets/fig-01-layers.svg)`.
- Every SVG must have: `viewBox` (mandatory), explicit `width`/`height` or CSS sizing, `<title>` and `<desc>` for accessibility.
- Hand-authored vector only: no embedded rasters, no scripts, no foreignObject.
- Diagrams of structure/flow may instead use Mermaid fenced blocks (```{mermaid}) when a diagram is clearer than hand-drawn SVG.
- Inline SVG in a chapter is allowed only for tiny (<10 lines) glyphs; anything bigger is an asset file.

## Formula standard

- Math is LaTeX: inline `$...$`, display `$$...$$`. Never images for math.
- Numbered equations carry a Quarto label: `$$ ... $${#eq-<slug>}` and are referenced as `@eq-<slug>`.
- Symbols are standardized per volume in the volume's front matter (a symbol table section in 00-front-matter.md); a symbol introduced in one chapter keeps its meaning in later chapters.

## Build

- `build.py` (at the corpus root, to be written) walks `manuscript/`, renders each volume with Quarto (`quarto render`), and writes HTML to `site/<volume>/` mirroring the markdown folder structure.
- The script does no content transformation; Quarto does the rendering. Its jobs are: validate the layout (frontmatter present, one H1, asset references resolve), order chapters, run Quarto, report broken links.

## Case links

- Corpus cases are referenced by ID (e.g., PY-03, DG-08) and resolved against LEDGER.md; chapters never paste case content, they summarize and point.

## References

- Quarto books (project structure, chapters in _quarto.yml): https://quarto.org/docs/books/
- Quarto cross-references (figures, equations): https://quarto.org/docs/authoring/crossrefs.html

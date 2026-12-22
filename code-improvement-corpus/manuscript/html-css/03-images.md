---
title: "Images: format, sizing, loading"
number: 3
objectives:
  - treat image bytes as a measured, per-format decision served per browser, not a default
  - reserve image geometry so the unit choice never becomes a layout shift
  - split loading policy by viewport position: eager for the LCP image, native lazy below the fold
---

# Images: the heaviest decision on the page

*Decision point:* **DP-WEB-4**.

## Hook

Images are the heaviest thing most pages ship, and the decision about
them is three decisions wearing one tag: what format, what geometry,
and when to load. The corpus has measured all three, and each
measurement overturns a default:

- The reflex default, WebP, was beaten by AVIF on every photo in one
  test: 12 to 43% smaller at matched quality (case WEB-20).
- The reflex optimization, lazy loading, damages the metric users feel
  most when applied to the wrong image: Chrome measured the LCP cost of
  over-lazy-loading (case WEB-04).
- The reflex pipeline, a bespoke thumbnailer, became a maintenance
  burden at encyclopedia scale until Wikimedia adopted an on-demand
  service (case WEB-28).

Defaults age. This chapter's rule is that images are a measured bet on
bytes, geometry, and timing, renewed periodically.

## The ways

**Format** - JPEG (the universal baseline), WebP, AVIF, served per
browser:

```html
<picture>
  <source type="image/avif" srcset="hero.avif">
  <source type="image/webp" srcset="hero.webp">
  <img src="hero.jpg" width="800" height="450" alt="Hero">
</picture>
```

**Sizing for the layout** - `srcset` and `sizes` let the browser pick by
viewport width and pixel density; intrinsic `width`/`height` reserve the
slot before the bytes arrive (chapter 01's budget).

**Loading policy** - eager for what the user came to see, native
`loading="lazy"` for what they scroll to:

```html
<img src="hero.jpg" width="800" height="450" alt="Hero">  <!-- LCP: eager -->
<img src="row-3.jpg" loading="lazy" width="300" height="200" alt="">  <!-- below the fold -->
```

**Pipeline** - pre-encoded variants versus an on-demand thumbnail
service: Wikimedia replaced a bespoke pipeline with Thumbor so every new
format or operation is configuration, not in-house engineering
(case WEB-28).

## Why they differ

**Format is the largest single bandwidth lever.** A cross-browser study
of real image distributions found WebP and AVIF give substantial byte
savings versus JPEG at comparable quality (case WEB-10), and the
head-to-head re-encoding test found AVIF 12 to 43% smaller than WebP on
every tested photo (case WEB-20). As a model, the shipped bytes for an
image collection are the sum of the cheapest measured format per image:

$$ B_{\text{img}} \;=\; \sum_{i} \min_{f} \big(B_f(i, q)\big), \qquad B_{\text{AVIF}} \approx (0.57 \ldots 0.88)\, B_{\text{WebP}} $${#eq-image-bytes}

@eq-image-bytes has two consequences. The min is a per-browser choice -
which is what `<picture>` expresses: serve the smallest measured format
each client supports, and keep a universal fallback. And the range is a
measurement with a date on it: the same write-up that dethrones WebP
insists on re-benchmarking AVIF itself later. The format decision is
not "pick the best format"; it is "pick the best measured format, per
browser, per year".

**Geometry is a promise, not a property of the file.** A reserved slot
sized from intrinsic `width`/`height` contributes zero to the CLS
budget (chapter 01, @eq-cls-budget), no matter when the bytes arrive;
an unreserved one shifts everything below it. This is WEB-03's measured
lesson applied to the heaviest element on the page, and it interacts
with the unit rule from chapter 02: reserve in the units the content
renders in.

**Loading is a trade with a measured failure mode.** Lazy loading saves
bytes for users on constrained networks - Chrome measured the savings
(case WEB-04) - but lazy-loading the LCP image delays the exact metric
the whole page is judged by, and Chrome's follow-up quantifies that
damage. The split is by viewport position: the hero is eager and
priority-hinted, everything below the fold is native `loading="lazy"`.
The native attribute also retires a whole class of JavaScript
lazy-loading libraries: prefer the platform feature over a
reimplementation of it.

**The pipeline decides whether any of this stays current.** Serving the
per-browser minimum of @eq-image-bytes means encoding many variants per
image. At Wikimedia scale, pre-encoding every variant by hand did not
survive contact with new formats; the on-demand service turned "add
AVIF" into configuration (case WEB-28). The pipeline is what keeps the
format decision renewable.

![Left: the format decision as measured bytes, AVIF 12 to 43% smaller than WebP on every tested photo, served per browser through picture with a JPEG fallback. Right: the loading split, the LCP image eager while below-the-fold images use native lazy loading, with intrinsic dimensions reserving the slot.](assets/fig-03-image-decisions.svg)

## Decision rule

- **Serve the smallest measured format per browser** via `<picture>`
  with type sources and a universal fallback; measure at your own
  quality targets (case WEB-10), and re-benchmark the default
  periodically (case WEB-20).
- **Always set intrinsic `width`/`height`** so the reserved slot
  contributes zero to the CLS budget (@eq-cls-budget; case WEB-03).
- **Eager for the LCP image, native `loading="lazy"` below the fold**
  (case WEB-04): lazy loading is a bandwidth tool, not a page-wide
  default.
- **Use `srcset`/`sizes`** for pixel density and layout width; let the
  browser pick rather than guessing the device.
- **Adopt a proven on-demand pipeline over bespoke transforms** when
  variants multiply (case WEB-28).

## From the field

- **WEB-10** (primary paper): the cross-browser format assessment; the
  foundation for the byte-savings claim.
- **WEB-20** (secondary, systematic re-encoding): AVIF 12 to 43% smaller
  than WebP on every tested photo; the reminder that defaults age.
- **WEB-04** (primary, Chrome): native lazy loading measured, including
  the over-use follow-up that quantifies the LCP damage.
- **WEB-28** (primary): Wikimedia's Thumbor migration; the pipeline rung
  of the same decision.
- Cross-reference: chapter 01's CLS budget (@eq-cls-budget) for the
  geometry promise, and WEB-03 for the measured cost of breaking it.

## Checks

1. Using @eq-image-bytes, explain what `<picture>` with type sources
   computes that a single default format cannot, and what the measured
   AVIF/WebP range says about how often the choice should be re-tested.
2. A teammate adds `loading="lazy"` to every image "for performance."
   Using case WEB-04, what does that do to the LCP image, and what is
   the correct split?
3. An image has no `width`/`height` attributes. Using chapter 01's
   @eq-cls-budget, state exactly what happens to the CLS score when the
   bytes arrive late, and what attribute pair fixes it.
4. Wikimedia replaced a bespoke thumbnailer with an on-demand service
   (case WEB-28). What does that decision buy when a new format appears,
   and why does it matter for keeping the format decision of
   @eq-image-bytes current?

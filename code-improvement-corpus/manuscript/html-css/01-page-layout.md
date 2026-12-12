---
title: "Page layout: flexbox vs grid vs floats and positioning"
number: 1
objectives:
  - classify a layout problem by dimensionality and let that pick the method
  - explain why the "grid is slower than flexbox" rule of thumb fails when measured
  - connect the layout method to layout stability: what the browser knows early, it cannot shift later
---

# Page layout: flexbox, grid, and the older ways

*Decision point:* **DP-WEB-1**.

## Hook

Ask how to lay out a page and someone will tell you which method is
faster. "Grid is slower than flexbox" was a repeatable search result for
years. Ben Frain decided to measure the dogma: 200 elements, the same
component written once with flexbox and once with grid, real paint
timings, results published (case WEB-31). In Chrome 127, grid won
(52.75 ms vs 54.84 ms average). In Safari 17.6, flexbox won (14.6 ms vs
18.25 ms). Same markup, same hardware class, opposite verdicts.

That is the hook's lesson: rendering performance almost never decides
your layout method. Something else does, and it is visible before you
write a line of CSS: the dimensionality of the problem.

## The ways

**Floats** - the legacy page-layout method: boxes pushed left or right,
text wrapping around them:

```css
.sidebar { float: left; width: 25%; }
.content { margin-left: 27%; }
.clearfix::after { content: ""; display: block; clear: both; }
```

**Absolute positioning** - coordinates against a positioned ancestor, out
of the normal flow entirely:

```css
.badge { position: absolute; top: 8px; right: 8px; }
```

**Flexbox** - one-dimensional distribution: items flow along a main axis,
and the cross axis follows the content:

```css
.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
```

**Grid** - two-dimensional commitment: rows and columns declared up
front, items placed into the cells (or left to auto-place):

```css
.shell {
  display: grid;
  grid-template-columns: 240px 1fr;
  grid-template-rows: auto 1fr auto;
  gap: 16px;
}
.widget { grid-column: 2; }
.featured { grid-column: span 2; }
```

**Multi-column** (`columns`) - text flowing into newspaper columns; the
right tool when the content is a run of text, not boxes.

## Why they differ

The methods differ in what they tell the browser, and when.

**Floats were for text wrap.** They were drafted into page layout by
necessity, and the costs show: collapsed container heights needing
clearfix hacks, source-order coupling, and geometry spread across
per-element margins. Every dimension is negotiated element by element,
so nothing about the page shape is declared anywhere.

**Absolute positioning removes elements from flow.** That is exactly
right for overlays (badges, modals, tooltips) and exactly wrong for
layout: siblings cannot see the positioned element, so it cannot reserve
space, and whatever it was occupying will collapse or shift.

**Flexbox distributes along one axis.** Declare the main axis and the
distribution rule (`space-between`, `center`, `stretch`), and the browser
handles the rest. The cross axis follows the tallest item. This is why
flexbox feels effortless for toolbars, nav rows, and card rows, and why
it fights you when you try to align things in two directions at once:
there are no rows, only a line.

**Grid commits both axes up front.** The template declares the tracks;
items land in cells, span cells, or auto-place into them. This is what
makes row-and-column alignment trivial (a dashboard where every card in
a row shares its height, without equal-height hacks) and what makes a
responsive page shell a single rule: `repeat(auto-fit, minmax(240px,
1fr))` expresses "as many columns as fit, all equal" with no media
queries at all.

**The measured non-factor: speed.** Case WEB-31's numbers killed the
folk rule: the two engines disagree about which method is faster on the
identical component, and both differences are small. The same write-up's
conclusion is the transferable one: test CSS performance dogma against
your own scenario; do not inherit it.

**The real cost axis: what the browser knows early.** Layout instability
is scored per shift as the viewport fraction affected times the shift
distance, summed over the visit:

$$ \text{CLS} \;=\; \sum_i \; \text{impact}_i \times \text{distance}_i, \qquad \text{reserved slot} \;\Rightarrow\; \text{shift}_i = 0 $${#eq-cls-budget}

A layout method that declares geometry up front (grid templates, flex
with explicit sizing, `aspect-ratio`, fixed-size ad slots) reserves space
before late content arrives, which is how the Telegraph fixed its
ad-driven shifts without losing ad revenue (case WEB-03) and how Yahoo!
JAPAN News turned CLS fixes into 15 percent more page views per session
(case WEB-16). A layout method that negotiates geometry late (floats
settling, absolutely positioned overlays pushing siblings) leaves the
sum in @eq-cls-budget to chance.

![The two modern layout models. Left: flexbox distributes items along one declared axis; the cross axis follows the content. Right: grid commits rows and columns up front, so items can align in both directions and span cells.](assets/fig-01-layout-models.svg)

## Decision rule

Classify the problem by dimensionality, $d$:

- **$d = 1$: a line of items** (toolbar, nav, tag row, button group, a
  single card's internals): flexbox. Its distribution and alignment
  vocabulary (`gap`, `space-between`, `align-items`) is exactly this
  problem.
- **$d = 2$: rows and columns that must line up** (page shell, dashboard,
  form with aligned labels, masonry-adjacent galleries): grid. Alignment
  in both directions and spanning are native, and `auto-fit`/
  `minmax` handles responsiveness without breakpoints.
- **They compose, and the composition is the idiomatic modern shape**:
  grid for the page skeleton, flexbox inside each component. MDN's
  guidance says the same in its relationship notes: grid sizes the
  structure, flex distributes content within it.
- **Floats**: only for their actual purpose, text wrapping around an
  image. Not for page layout.
- **Absolute positioning**: overlays and decorations that should not
  affect flow. Never for anything that siblings must flow around.
- **Do not let rendering speed pick for you** (case WEB-31): the engines
  disagree with each other and with the folklore.

## From the field

- **WEB-31** (primary measurement): 200 elements, flex vs grid, paint
  timings over 20+ refreshes: Chrome 127 grid 52.75 ms vs flex 54.84 ms;
  Safari 17.6 flex 14.6 ms vs grid 18.25 ms. The dogma dies on contact
  with a measurement, and the test files are published for you to rerun.
- **WEB-03** (primary): the Telegraph reserved space for late-loading ads
  and embeds and substantially improved CLS without losing ad revenue:
  the layout system's job is to know the geometry early.
- **WEB-16** (primary): Yahoo! JAPAN News cut CLS and gained 15 percent
  more page views per session; layout stability is a reader-facing
  metric, not a linter rule.
- Cross-reference: **WEB-29** (container queries) moves the responsive
  half of this decision from the viewport to the component, and
  **WEB-18** shows web fonts causing the same unreserved-geometry shifts
  in a different costume.

## Checks

1. A card row needs every card to share its height regardless of content.
   Which method makes that automatic, and what would you be fighting in
   the other one?
2. Case WEB-31 found grid faster in Chrome and slower in Safari on the
   same component. What does that imply about choosing a layout method
   by benchmark at all?
3. An ad slot renders 280 px tall after load and pushes the article down.
   Using @eq-cls-budget, name the two terms and the one property of the
   layout that zeroes both.
4. A teammate proposes absolutely positioning a "sidebar" at `left: 0`
   next to flowed content. What breaks, and which two methods would you
   offer instead?

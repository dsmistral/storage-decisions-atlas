---
title: "Sizing units: px vs em vs rem vs vh/vw vs ch"
number: 2
objectives:
  - state what each CSS unit resolves against, and what user setting each one honors or ignores
  - use the measured user-preference population to decide where rem is mandatory and px is a documented exception
  - keep the unit choice consistent with the geometry promises of chapter 01
---

# Sizing units: what your CSS listens to

*Decision point:* **DP-WEB-2**.

## Hook

Every CSS length resolves against something: a root element, a parent
element, the viewport, a glyph. Which something it is decides whether a
user's font-size preference - set deliberately, often to compensate for a
visual disability - reaches your type or dies at the cascade.

For years the argument against honoring that preference was an assumption:
nobody changes the default 16px. The Internet Archive measured it (case
WEB-33): 3.08% of visitors browsed with a non-default root font size,
a bigger population than the market share of browsers like Internet
Explorer, Edge, or Opera Mini - browsers that teams routinely spend real
sprints supporting. The unit choice is not styling trivia; it decides
whether that population exists for your site at all.

## The ways

**px** - an absolute length in CSS pixels. Ignores the user's font-size
preference entirely:

```css
.card__title { font-size: 20px; }      /* same for every user */
```

**rem** - relative to the *root* element's font size, which the user's
preference sets. One number, page-wide scale:

```css
html { font-size: 100%; }              /* the user's choice, untouched */
.card__title { font-size: 1.25rem; }   /* scales with the user's root size */
```

**em** - relative to the *parent's* computed font size. Compound nesting
grows multiplicatively, which is both its power (component-relative
padding) and its trap (nested surprises):

```css
.alert { font-size: 0.875em; padding: 1em; }  /* padding follows the alert's own size */
```

**vh / vw** - relative to the viewport's height/width. For full-screen
composition; note the mobile-browser chrome caveat that makes the small
viewport variants worth knowing.

**ch** - the width of the "0" glyph of the current font. The honest unit
for character-count targets (line lengths, monospace columns).

## Why they differ

**What each unit listens to.** A length in rem listens to exactly one
user setting: the root font-size preference. em listens to the parent
element, so it tracks user preference too, but through the component's
own scale. px listens to nothing the user controls; vh/vw listen to the
window. The user-preference population measured in WEB-33 - 3.08% at the
Internet Archive - is precisely the population whose setting rem and em
honor and px silently overrides. As a model, for a design size $k$ and a
user root multiplier $u$ (1 by default):

$$ S(u) \;=\; k \cdot u \;\text{(rem, em)}, \qquad S(u) \;=\; k \;\text{(px)}, \qquad P(u \neq 1) \;=\; 3.08\% $${#eq-user-font-size}

With px, the render ignores $u$ for everyone; with rem, the 3.08% get
exactly the size they asked for. @eq-user-font-size is also the honest
way to read the zoom question: browser *zoom* multiplies everything,
px included, so zooming users are fine either way. The measured gap is
the *preference*-setting population, and the study's own conclusion is
the standard to apply: either support the preference or make a conscious,
documented decision not to.

![Left: what each unit resolves against, root element, parent, viewport, glyph. Right: the measured user-preference population, 3.08% of Internet Archive visitors at a non-default root font size (case WEB-33), larger than several browser market shares teams support with dedicated work.](assets/fig-02-sizing-units.svg)

**The rationale rule.** Josh Comeau's decision model, offered as design
rationale rather than a measurement, fits the mechanism above: if the
value *should* grow when the user's default font size grows, use rem;
if it should not (hairline borders, decorative shadows, a 1px underline
that must stay a hairline), px is correct. The unit choice encodes an
answer to "does this value track the user's type scale?"

**Units and the geometry promises of chapter 01.** Chapter 01's CLS
budget (@eq-cls-budget) is about reserving geometry before content
arrives; the unit choice decides what that geometry scales with. A
reserved slot sized in px stays fixed while its rem-sized content grows
with the user's preference - the mismatch becomes either clipping or a
shift, exactly the class of bug WEB-03's reserved-geometry fixes and
WEB-18's font-metric overrides eliminate. Reserve in the same units your
content will render in.

## Decision rule

- **Type scale and spacing that should track the user: rem.** It is one
  knob with page-wide effect, and it is what makes the measured 3.08%
  (case WEB-33) served instead of overridden.
- **Component-relative sizing inside a component: em** (padding that
  scales with the element's own text), used deliberately because of the
  nesting compounding.
- **Values that must not scale: px**, as a documented exception (hairlines,
  decorative effects), per the rationale rule above.
- **Full-viewport composition: vh/vw** (know the small-viewport variants
  for mobile), **character-count targets: ch**, **container-relative
  fractions: %**.
- **Reserve geometry in the units the content renders in** (chapter 01's
  budget; cases WEB-03, WEB-18), so a user preference cannot turn a
  reserved slot into a shift.

## From the field

- **WEB-33** (primary study, fetched via secondary write-ups): 3.08% of
  Internet Archive visitors at a non-default root font size, higher than
  the market shares of browsers teams routinely support; the population
  px sizing silently excludes.
- **WEB-18** (primary): font-metric overrides and font-display measured
  against layout shift - the geometry/unit interaction when fonts swap.
- **WEB-03** (primary): reserved geometry preventing ad-and-embed CLS -
  chapter 01's budget in practice.
- Cross-reference: chapter 01's layout-model chapter (DP-WEB-1) and its
  CLS budget; WEB-16's measured engagement gains from CLS fixes show the
  same geometry promises paying off in user behavior.

## Checks

1. Using @eq-user-font-size, state what a 20px heading renders as for a
   user whose root font size is set to 24px, and what a 1.25rem heading
   set on a 16px design renders as for the same user.
2. A teammate argues px is fine "because browser zoom scales everything."
   Using case WEB-33, which population is that argument silently about,
   and how large was it at the Internet Archive?
3. The rationale rule says: "if the value should grow with the default
   font size, use rem." Classify: a card's padding, a hairline divider,
   a full-screen hero, a 70-character line-length target.
4. A reserved ad slot is sized in px while the surrounding text is rem.
   Using chapter 01's CLS budget and cases WEB-03/WEB-18, explain what
   can go wrong when a user with a non-default font size loads the page.

---
title: "Updating the DOM: strings, nodes, and reactivity"
number: 3
objectives:
  - name the ways to change a rendered page and what each one pays on every update
  - choose update granularity by the size of the change, not by framework habit
  - combine the update model with virtualization when lists grow long
---

# Updating the DOM: who pays for every change

*Decision point:* **DP-JS-6**.

## Hook

One dashboard, one dropdown click, two frameworks, the same interface:
filters, a KPI header, a 10,000-row grid. The React app's median latency
for continuous row updates was 8,298 ms and it made 25,168 DOM mutations;
the Solid app, on the identical UI, took 541 ms and made 52 mutations
(case JS-09). Even parked idle for 30 seconds, the React app kept
mutating the DOM about 10,000 times; the signals app mutated it twice.

Nothing in the second app is "optimized". The difference is the update
model, and it is measurable down to individual nodes: in a controlled
node-append benchmark, adding 5,000 DOM nodes took direct DOM updates 149
ms and default virtual DOM rendering 4,036 ms, roughly 27 times as long
(case JS-18). This chapter is about where that 27x lives and how to avoid
paying it.

## The ways

**innerHTML strings** - rebuild a whole region as an HTML string and
assign it:

```js
// one assignment replaces the entire subtree
list.innerHTML = items.map((it) => `<li>${it.name}</li>`).join('');
```

Fast to write, and it destroys everything the old subtree held: event
listeners, focus, scroll position, any state the browser kept in those
nodes. The interpolation is also an injection hole the moment any
interpolated value comes from a user.

**Direct node updates** - create or touch exactly the nodes that changed:

```js
// touch only what changed
const li = document.createElement('li');
li.textContent = item.name;          // never parses HTML
list.appendChild(li);

row.querySelector('.price').textContent = fmt(newPrice);
```

Verbose, safe by default, and, as the benchmark above shows, the fastest
thing a browser can be asked to do.

**Templates and fragments** - parse once, clone many, commit once:

```html
<template id="row-tpl">
  <li class="row"><span class="name"></span><span class="price"></span></li>
</template>
```

```js
const tpl = document.getElementById('row-tpl');
const frag = document.createDocumentFragment();
for (const item of items) {
  const node = tpl.content.cloneNode(true); // parsed once, cloned cheaply
  node.querySelector('.name').textContent = item.name;
  frag.appendChild(node);
}
list.appendChild(frag); // one layout pass instead of one per row
```

**Virtual DOM reconciliation** (React, Vue) - you describe the UI as a
function of state; on every change the framework re-runs the affected
components, builds a new in-memory tree, diffs it against the previous
one, and patches the differences into the real DOM.

**Fine-grained signals** (Solid, Angular signals, Preact signals, and the
TC39 signals proposal) - the runtime records which computations and DOM
bindings read each value; a write to a value re-runs exactly those
consumers. No tree is built and nothing is diffed.

## Why they differ

Strings and node updates differ in what survives an update: an innerHTML
assignment throws the live subtree away and builds a new one; direct
updates keep the tree and move it. Templates sit between them: parse
once, clone safely, batch through a fragment so the browser lays out once
instead of once per row.

The frameworks differ in what they must compute to stay correct, and that
is the whole story. A virtual DOM framework cannot know which binding a
state change affects, so it re-renders the component subtree and diffs it
"just in case". A signals runtime recorded the read at bind time, so it
knows exactly which bindings depend on the value that changed. As a
model, with $s$ the size of the re-rendered subtree and $k$ the size of
the actual change (usually $k \ll s$):

$$ C_{\text{update}} \;=\; C_{\text{render}}(s) + C_{\text{diff}}(s) + C_{\text{patch}}(k) \quad\text{versus}\quad C_{\text{update}} \;=\; C_{\text{write}}(k) $${#eq-update-cost}

Both models are correct. @eq-update-cost says they are correct at
different prices: the virtual DOM pays for $s$ on every change whether or
not $s$ changed; signals pay for $k$. The field results below are this
model with numbers attached.

- **Node append, 5,000 nodes** (case JS-18): direct DOM updates 149 ms; a
  compiler-batched React compatibility layer 172 ms, only 15% more; keyed
  rendering 4,022 ms; default virtual DOM rendering 4,036 ms. The diff,
  not the DOM, is the cost, and precomputing interactive regions at
  compile time bought back all but 15% of it. In production, migrating
  Wyze's Next.js Web View cut total compute from 10,126 ms to 6,571 ms
  (35.11% faster) and scripting from 7,497 ms to 1,650 ms.
- **10,000-row grid, six scenarios, 120 measured runs** (case JS-09): the
  signals implementation cut update latency by 30 to 94%, DOM mutations
  by up to 99.9% (sorting a column: 101,997 mutations vs 7), and heap use
  by 70 to 75%. The fine print matters: React ran without memoization or
  virtualization on desktop Chromium, so the numbers isolate the
  architecture, not the best a tuned React app can do. Hand-tuned React
  (memo boundaries, split components) reconstructs by hand the dependency
  information a signals runtime records automatically.

![Left: one state change arriving in each model. The virtual DOM re-renders and diffs a whole subtree to find the k changed bindings; signals follow recorded edges and touch only k bindings. Right: measured node-append of 5,000 DOM nodes from case JS-18; the short bars are drawn to scale, direct updates are about 27 times faster here.](assets/fig-03-dom-update-costs.svg)

**None of this removes node count.** @eq-update-cost prices updates to
nodes that already exist. A 10,000-row list still pays for 10,000 rows of
memory, style, and layout on first render and on scroll, whatever the
update model (case JS-03). That is why virtualization is orthogonal and
combinable: keep roughly the viewport plus a buffer worth of nodes in the
DOM regardless of framework (case JS-03). Discord's React Native work
attacked the same quantity from the other side: fewer nodes and less work
crossing the JS-to-native boundary bought stable 60 fps scrolling (case
JS-02).

## Decision rule

- **Never innerHTML untrusted input.** If you use it at all, reserve it
  for static trusted markup, and prefer a `<template>`.
- **No framework, small dynamic region: direct node updates**
  (`textContent`, `classList`, `appendChild`), batched through a
  fragment. This is the measured floor (case JS-18).
- **Framework app, default workload: a virtual DOM library is fine.**
  Measure before tuning. When a subtree is large and updates frequent,
  add memo boundaries or split components (that is the virtual DOM tax
  being paid manually), or consider a signals-based framework for
  update-heavy UIs (case JS-09).
- **Long lists: virtualize, whatever the framework** (cases JS-03,
  JS-02). The update model and the node count are two different budgets;
  pay both deliberately.
- **Compile-time precomputation and fine-grained reactivity are the two
  structural fixes** for a measured reconciliation cost (cases JS-18,
  JS-09). Both keep the declarative model and delete the diff.

## From the field

- **JS-18** (primary, ACM SAC 2023): node-append 149 ms direct DOM vs
  4,036 ms virtual DOM; compiler batching within 15% of direct; Wyze
  production migration 35.11% faster loads.
- **JS-09** (primary paper + practitioner benchmark): signals vs virtual
  DOM on a 10,000-row grid: latency 30 to 94% lower, mutations up to
  99.9% fewer, heap 70 to 75% lower.
- **JS-03** (secondary): DOM node count, not JS speed, is the binding
  constraint in heavy lists; virtualization is the standard fix.
- **JS-02** (primary, Discord): in a JS-driven native app, the win was
  fewer nodes and less bridge traffic, not component micro-tuning.
- Cross-references: chapter 01 scheduled what runs, chapter 02 chose what
  ships; this chapter prices what happens on every change after both.

## Checks

1. Using @eq-update-cost, explain why sorting a 10,000-row table produced
   101,997 DOM mutations in the virtual DOM app and 7 in the signals app
   (case JS-09).
2. A teammate proposes rebuilding a slow React list view as innerHTML
   strings "because strings are faster". What does the chapter say the
   string approach costs beyond speed, and which measured alternative is
   within 15% of direct DOM updates for bulk insertion (case JS-18)?
3. Case JS-03 claims DOM node count, not JS speed, binds large lists.
   Which part of the JS-18 measurement concerns the diff, and why does
   that make virtualization a separate decision?
4. Your app shows a live price ticker, one cell updating ten times a
   second, inside a large table. Sketch the decision rule: which update
   model fits the change size, and when do memo boundaries or signals
   stop helping?

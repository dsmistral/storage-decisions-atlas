---
title: "Module systems: ESM vs CommonJS vs UMD"
number: 2
objectives:
  - explain why static import declarations let tools measure and shrink what you ship
  - choose ESM for new code and know the two escape hatches: legacy interop and dynamic import()
  - treat module format as a security boundary, not just packaging
---

# Module systems: ESM, CommonJS, and the static edge

*Decision point:* **DP-JS-2**.

## Hook

In 2021 one of npm's most-depended-on packages, chalk, published v5 with a
breaking change that had nothing to do with its API: it became pure ESM,
dropped to zero dependencies, and its install size fell to less than half
of v4 (case JS-14). Same features. The module format did that.

Around the same period, a production team cut their JavaScript bundle from
1.83 MB to 165 KB, about a 91% reduction (case JS-06), and the headline
rule in their write-up is *dependency-first*: the wins came from removing
and replacing libraries and splitting code, not from build-flag tuning.

Both results share one mechanism, and it is the subject of this chapter:
the difference between a module graph the tools can see before the program
runs (ESM) and a graph discovered while it runs (CommonJS). Chapter 01 was
about scheduling what runs; this chapter is about what ships before any of
it can run.

## The ways

**CommonJS (CJS)** - the Node.js original. `require` is a function call,
so the graph is whatever the calls turn out to be:

```js
// edges decided while the program runs
const lib = require('./lib');
const name = process.env.FMT || './fmt';
const mod = require(name);   // the argument is computed at runtime
module.exports = { lib, mod };
```

**ESM** - the standard, in browsers and modern Node. `import` is a
declaration, evaluated before any of the module's code runs:

```js
// the whole graph is known before the program runs
import lib from './lib';
import { table } from './fmt';

export function render() {
  return table(lib.rows());
}
```

**UMD** - the bridge era: one file that attaches to `module.exports` when
loaded by Node and to a global when loaded by a browser script tag. It
still exists inside older libraries; do not publish new UMD.

**dynamic `import()`** - ESM's own escape hatch. It returns a promise for
a module loaded on demand, and it is the primitive code-splitting is built
from:

```js
button.addEventListener('click', async () => {
  const heavy = await import('./heavy-chart');
  heavy.draw();
});
```

## Why they differ

**The static edge.** Every `import` declaration is a fixed string, so the
complete module graph exists at parse time. `require` is a function whose
argument can be computed, so the graph exists only at runtime, one call at
a time. A bundler that must be correct for every possible `require` cannot
assume a package is unused, so it ships whole packages. With a static
graph it can compute the reachable set exactly and drop everything else.
As a model:

$$ B_{\text{ship}} \;=\; B_{\text{used}} \;+\; B_{\text{dead}}, \qquad B_{\text{dead}} \;\to\; 0 \;\text{only if the graph is static} $${#eq-dead-bytes}

Shipped bytes are the bytes the program's live paths use plus the dead
bytes carried along; tree-shaking can only delete the dead part when the
static graph tells it what "dead" is. This is the mechanism behind the two
field results, at two different stages of shipping:

- **In the bundle** (case JS-06): 1.83 MB to 165 KB. The big wins were
  dependency-first: removing and replacing libraries (deleting dead bytes
  wholesale) and code-splitting with dynamic `import()` (deferring bytes
  the first screen never runs). Tree-shaking polished what remained.
- **On disk** (case JS-14): chalk's move to pure ESM let the package
  bundle its own dependencies into one file with no separate packages in
  the install closure, moving rarely used methods to named exports; the
  release notes put the install size at less than half of v4.

![Left: a CommonJS graph whose edges exist only at runtime, so whole packages ship. Right: an ESM graph known at parse time, with an unused export pruned. Bottom: the measured shipped-bytes results from cases JS-06 and JS-14.](assets/fig-02-module-graphs.svg)

**Modules are boundaries, not just packaging.** Cloudflare Workers
originally borrowed the browser Service Worker model: one global scope,
event listeners, environment bindings injected into globals, visible to
every library in the Worker (case JS-13). ES module workers made the
wiring explicit: a default export with named handlers, and environment
bindings passed to each handler as a parameter instead of sprinkled into
the global scope. Cloudflare's stated motivation is security: explicit
bindings "can prevent a compromised or nosy third-party library from
enumerating all your variables or secrets". The Service Worker format
stays supported, so this was a structural upgrade offered, not forced.

**What static does not buy.** ESM changes what ships and where the
boundaries are; it does not change the scheduling of what runs. Chapter
01's concurrency-wall model still governs runtime behavior, and an ESM
bundle with a huge $B_{\text{used}}$ is still slow to parse and execute.
@eq-dead-bytes removes the $B_{\text{dead}}$ term; it says nothing about
$B_{\text{used}}$.

## Decision rule

- **New code: ESM everywhere** (browsers and modern Node). It is the
  standard, and it is where the ecosystem's distribution wins are landing
  (cases JS-14, JS-06).
- **CommonJS: legacy interop only.** Consume it when a dependency requires
  it; do not extend it in new code.
- **Big or rarely used feature: dynamic `import()`.** This is what
  code-splitting is made of, and it is one of the moves that actually
  moved the needle in the bundle case (JS-06).
- **Publishing a library: ESM-first, with a major-version bump, a
  migration note, and an explicit statement that the previous major still
  works** (JS-14's playbook). Keep a CJS build only if your consumers
  demonstrably need it.
- **Treat the module system as a boundary: anything in globals should
  move into explicitly passed bindings** (case JS-13).

## From the field

- **JS-14** (primary, release notes): chalk 5 goes pure ESM, zero
  dependencies, install size less than half of v4; the distribution
  playbook for ESM-only libraries.
- **JS-06** (secondary write-up of a production campaign): 1.83 MB to
  165 KB; the dependency-first ordering of bundle work.
- **JS-13** (primary, Cloudflare): module format as a security boundary,
  globals to explicit bindings, legacy format kept working.
- Cross-reference: chapter 01's cost model is about the runtime this
  format ships; both decisions are made before the first line executes.

## Checks

1. Using @eq-dead-bytes, explain why a bundler can drop an unused export
   from an ESM dependency but must include an entire package reached
   through a computed `require`.
2. A teammate proposes tuning the bundler's minification settings to cut
   a 1.83 MB bundle. Using case JS-06, what does the measured record say
   about where the wins actually were?
3. Case JS-13 names a security property that module format enables. Name
   the concrete mechanism, and one place in your own code where state
   reachable through a global could instead be passed explicitly.
4. Case JS-14 shows a library going ESM-only with a major bump and an
   explicit statement that the previous major still works. Why does the
   escape hatch matter, and what would break if it were missing?

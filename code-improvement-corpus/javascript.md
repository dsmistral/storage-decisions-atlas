# JavaScript cases

## JS-01: Writing JavaScript the V8 optimizer can keep optimized
- Source: [Writing JavaScript that V8 can actually optimize](https://dev.to/dre-drey/writing-javascript-that-v8-can-actually-optimize-3en3) (secondary); deeper background: [A deep dive into the inner workings of JavaScript engines](https://www.audreydoyen.com/blog/en/js-engines-and-v8-en) (secondary)
- Context: Any hot JS running on V8 (Chrome, Node, Edge).
- Problem: Optimizing compilers bail out (deoptimize) on patterns like changing object shapes, polymorphic call sites, and shape-destroying restructures written without knowledge of how V8 works.
- Change: Shape-stable objects, monomorphic functions in hot paths, consistent property initialization order, avoiding shape-destroying patterns.
- Measured result: Technique-level; measure with `--trace-deopt` / `--trace-opt` before and after.
- Transferable rule: In JS, optimization often means *not undoing the engine's work*: keep shapes stable in hot code, and verify with deopt traces rather than folklore.

## JS-02: Discord: native-level performance with React Native on iOS
- Source: [How Discord achieves native iOS performance with React Native](https://discord.com/blog/how-discord-achieves-native-ios-performance-with-react-native) (primary)
- Context: Discord's iOS app, fast-scrolling message lists.
- Problem: A JS-driven chat UI could not keep 60fps on low-end devices with the obvious React patterns.
- Change: Measured and removed JS-thread work: minimized bridge traffic, moved work off the JS thread, flattened view hierarchies, tuned list rendering.
- Measured result: Smooth 60fps scrolling on target devices; details and profiling method in the post.
- Transferable rule: In React/JS UIs, the win usually comes from reducing work crossing the JS/native boundary and virtualizing long lists, not from micro-tuning components.

## JS-03: List virtualization for very large lists
- Source: [List Virtualization: Rendering Millions of Rows Without Breaking the Browser](https://ehosseini.info/articles/list-virtualization/) (secondary)
- Context: Any data-table or feed UI in the browser.
- Problem: Rendering thousands of DOM nodes freezes layout and paint and exhausts memory.
- Change: Render only visible rows plus a window, with stable scroll geometry.
- Measured result: Technique-level; the article analyzes the rendering-cost model.
- Transferable rule: DOM node count, not JS speed, is usually the binding constraint in heavy UIs; virtualization is the standard fix.

## JS-04: TypeScript at Slack
- Source: [TypeScript at Slack](https://slack.engineering/typescript-at-slack/) (primary)
- Context: Slack's desktop app codebase.
- Problem: A large JavaScript codebase made refactoring risky and bugs hard to catch before release.
- Change: Adopted TypeScript for new code with a path for existing code, plus shared conventions and tooling.
- Measured result: Qualitative reliability and maintainability gains; details in the post.
- Transferable rule: Gradual typing is to JS what mypy was to Dropbox (PY-05); the payoff grows with codebase size and team turnover.

## JS-05: Airbnb ts-migrate: tooling the migration itself
- Source: [ts-migrate: A Tool for Migrating to TypeScript at Scale](https://medium.com/airbnb-engineering/ts-migrate-a-tool-for-migrating-to-typescript-at-scale-cd23bfeb5cc) (primary)
- Context: Airbnb's large frontend JavaScript estate.
- Problem: Hand-migrating a huge JS codebase to TypeScript was impractical file by file.
- Change: Built codemod tooling (ts-migrate) that converts projects wholesale in progressively stricter phases.
- Measured result: Large-scale TS adoption achieved with the tool; details in the post.
- Transferable rule: At scale, write the migration tool, not the migration; codemods turn a years-long project into weeks.

## JS-06: Bundle size: 1.83 MB to 165 KB
- Source: [How we cut our JS bundle from 1.83 MB to 165 KB, and what actually moved the needle](https://medium.com/@pratyushkumarchakra/how-we-cut-our-js-bundle-from-1-83-mb-to-165-kb-and-what-actually-moved-the-needle-cbbe49078745) (secondary)
- Context: Production web application.
- Problem: Bloated JavaScript bundle slowed loading.
- Change: Code-splitting, dependency audit, tree-shaking, replacing heavy libraries.
- Measured result: 1.83 MB to 165 KB (about a 91% reduction, per the write-up).
- Transferable rule: Bundle-size work is dependency-first: the biggest wins are removing or replacing libraries, not build-flag tuning.

## JS-07: React Compiler: automatic memoization
- Source: [Meta's React Compiler 1.0 brings automatic memoization to production, InfoQ](https://www.infoq.com/news/2025/12/react-compiler-meta/) (primary); measurement write-up: [How React Compiler performs on real code](https://www.developerway.com/posts/how-react-compiler-performs-on-real-code) (secondary)
- Context: React's compiler that memoizes components automatically at build time.
- Problem: Manual memoization (`useMemo`/`memo`/`useCallback`) is error-prone, incomplete, and clutters code; missed memoization causes wasted re-renders.
- Change: Let the compiler insert memoization automatically; teams adopt it instead of hand-tuning.
- Measured result: Real-code measurements show re-render reductions on typical apps, with caveats (the write-up benchmarks where it helps and where it does not).
- Transferable rule: When a compiler can apply an optimization uniformly, hand-written micro-optimizations become maintenance burden; move optimization from human review to build tooling.

## JS-08: Modular rendering and adaptive hydration in React
- Source: [Improving Front-end Performance through Modular Rendering and Adaptive Hydration (MRAH) in React Applications (arXiv:2504.03884)](https://arxiv.org/html/2504.03884v1) (primary paper)
- Context: Academic study of islands-style partial hydration applied to React applications.
- Problem: Hydrating an entire page wastes main-thread time on regions that never become interactive.
- Change: Modular rendering with adaptive hydration decisions per region.
- Measured result: Measured improvement in interactivity metrics versus full hydration (figures in the paper).
- Transferable rule: Ship less JavaScript per region and hydrate only interactive islands; the technique generalizes across frameworks even when the framework lacks native islands support.

## JS-09: Signals and fine-grained reactivity versus the virtual DOM
- Source: [Signal-First Architectures: Rethinking Front-End Reactivity (arXiv:2506.13815)](https://arxiv.org/pdf/2506.13815) (primary paper); practitioner benchmark: [I Benchmarked Signals vs Virtual DOM](https://dev.to/mike_hanol_e21eef42461b5e/i-benchmarked-signals-vs-virtual-dom-heres-what-i-found-3do7) (secondary)
- Context: The industry-wide shift from virtual-DOM diffing to fine-grained signal-based updates (Solid, Svelte 5, Vue, Angular, and React's evolving model).
- Problem: VDOM re-renders recompute and diff far more than the UI that actually changed; update cost scales with component-tree size rather than change size.
- Change: Fine-grained reactive graphs that update only the affected DOM nodes, plus compiler assistance.
- Measured result: The paper and benchmarks show lower update cost and better scaling with tree size for signal-based models; figures in each.
- Transferable rule: Choose reactivity granularity by change-size, not framework habit: when UI updates are frequent and localized, fine-grained signals avoid the VDOM tax (pairs with JS-07's compiler-based memoization).

## JS-10: Shopify: building blocks of high-performance Hydrogen storefronts
- Source: [Building Blocks of High Performance Hydrogen-powered Storefronts, Shopify Engineering](https://shopify.engineering/high-performance-hydrogen-powered-storefronts) (primary)
- Context: Shopify's React-based Hydrogen stack for commerce storefronts.
- Problem: Storefront performance directly moves conversion; React storefronts ship a lot of JavaScript by default.
- Change: First-party architecture guidance and implementation: streaming SSR, aggressive caching, preloading, and careful client hydration budgets.
- Measured result: The post documents the techniques and their performance rationale on real storefronts.
- Transferable rule: For commerce, treat each rendering decision (stream, cache, preload, hydrate) as a measured lever; the platform team's defaults become every merchant's ceiling or floor.

## JS-11: Chrome's Speedometer 3.1 record: a whole-stack optimization campaign
- Source: [Chrome achieves highest score ever on Speedometer 3.1, saving users millions of hours, Chromium Blog](https://blog.chromium.org/2025/06/chrome-achieves-highest-score-ever-on.html) (primary); [A Double Victory for Web Speed: Speedometer 3.1 and JetStream 3, Google blog](https://blog.google/chromium/a-double-victory-for-web-speed-chrome-breaks-records-again-on-speedometer-31-and-jetstream-3/) (primary)
- Context: Chrome's V8, rendering, and browser teams, measured by the Speedometer 3 and JetStream 3 suites (real-world workload proxies).
- Problem: Sustained browser responsiveness on modern web-app workloads.
- Change: A long-running cross-team campaign of engine and rendering optimizations, tracked against public benchmarks (instantiate DG-11 at browser scale).
- Measured result: Record benchmark scores, with Google framing the aggregate effect as "millions of hours" of user time saved per year.
- Transferable rule: Choose benchmarks that proxy real workloads (Speedometer runs real web-app patterns), make them public, and let many teams optimize against the same scoreboard; the sum of small wins becomes a headline number.

## JS-12: SolidStart in production: a signals-first app experience report
- Source: [Shipping our first production app with SolidStart](https://servorien.com/blog/solidstart-first-production-app/) (secondary)
- Context: A team shipping a production app on SolidJS/SolidStart (fine-grained signals, cf. JS-09).
- Problem: Evaluating whether the signals model holds up outside benchmarks, in real product development.
- Change: Built and shipped with SolidStart; documented ergonomics, performance, and ecosystem gaps versus React.
- Measured result: Experience-level: the fine-grained model delivered the expected update efficiency; costs were ecosystem and hiring familiarity. See the post.
- Transferable rule: Reactivity granularity (JS-09) is only half the decision; the other half is ecosystem depth. Adopt the newer model where change-frequency pays for the thinner ecosystem.

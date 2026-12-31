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
- Note (2026-12-31): the practitioner benchmark in this entry published full tables: continuous row updates React median 8,298 ms vs Solid 541 ms (93.5% faster) with 25,168 vs 52 DOM mutations; column sorting 101,997 vs 7 mutations; heap 70 to 75% lower in all six scenarios (idle: 2,472.70 MB vs 675.05 MB); idle React still mutated the DOM 10,005 times vs 2. Caveats stated by the author: React ran without memoization, desktop Chromium only, no virtualization; 10 runs per scenario per framework, 120 runs total.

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

## JS-13: Cloudflare Workers moved from the Service Worker API to ES modules
- Source: [JavaScript modules are now supported on Cloudflare Workers, Cloudflare Blog](https://blog.cloudflare.com/workers-javascript-modules/) (primary)
- Context: The Workers runtime originally borrowed the browser "Service Worker" API (global addEventListener) as its execution model.
- Problem: Globals as the wiring mechanism scaled badly: environment variables were injected into the Worker's global scope, visible to every library in the Worker, and the event-listener style gave no module boundaries.
- Change: Added ES module workers as the standard model: a default export with named handlers, environment bindings passed explicitly per handler instead of sprinkled into globals, and a context object for waitUntil background work. The Service Worker format stays supported - Cloudflare explicitly commits to not forcing rewrites.
- Measured result: Decision-level: the change is a security and structure improvement, not a benchmark - the stated motivation is that explicit bindings "can prevent a compromised or nosy third-party library from enumerating all your variables or secrets".
- Transferable rule: For DP-JS-2, modules are not just packaging: static imports create real module boundaries, and any state that used to live in globals (env, secrets) should move into explicitly passed parameters.
- When not to apply: Legacy Service Worker-format workers on the platform keep working; migration is a choice tied to the security model, not an emergency.


## JS-14: chalk 5 goes pure ESM: zero dependencies, install size less than half of v4
- Source: [chalk v5.0.0 release notes, chalk/chalk GitHub](https://github.com/chalk/chalk/releases/v5.0.0) (primary)
- Context: One of npm's most-depended-on packages switches its distribution model.
- Problem: CJS's require-everything model and separate dependency packages bloat installs and complicate tooling.
- Change: Published as pure ESM (with a documented migration path and the explicit statement that staying on v4 is fine), moved rarely used methods to named exports or split packages, and bundled dependencies so chalk has none.
- Measured result: "The install size is less than half of v4"; the package went from multiple dependencies to zero.
- Transferable rule: For DP-JS-2, ESM is where the ecosystem's distribution wins are landing (tree-shaking, bundling, smaller installs); libraries that go ESM-only do so deliberately, with major-version bumps and migration notes - the DP-JS-2 decision rule (new code ESM) is what this looks like in practice.
- When not to apply: Consumers pinned to old Node or CJS-only toolchains can stay on the previous major, which is exactly why the release says so.

## JS-15: The V8 campaign that made async/await cheap
- Source: [Faster async functions and promises, V8 blog](https://v8.dev/blog/fast-async) (primary, by the V8 team, with benchmarks)
- Context: The engine-level campaign between V8 v5.5 (Node 7) and V8 v6.8 (Node 10) to make promises and async functions fast.
- Problem: Async code had a reputation for being slow; per-`await` overhead was real: two extra promise allocations and at least three microtask ticks per await, per the then-current specification.
- Change: TurboFan, the Orinoco GC, and two specification-level fixes: reuse the awaited promise instead of wrapping it (three microticks to one), and drop the internal throwaway promise.
- Measured result: Promise.all improved 8x between Node 7 and Node 10; promise-heavy HTTP middleware frameworks served measurably more requests per second; after the optimization async/await outperforms hand-written promise chains.
- Transferable rule: The overhead of a language abstraction is a dated fact, not a law; engines and specs move. The shape you express (how many operations run at once) is a different cost, and no engine will fix it for you.

## JS-16: The 8-hour migration: unbounded Promise.all vs capped and batched
- Source: [Optimizing Async Operations: When Promise.all Destroys Your Performance, dev.to (Alex Aslam)](https://dev.to/alex_aslam/optimizing-async-operations-when-promiseall-destroys-your-performance-and-when-to-use-loops-35bo) (secondary)
- Context: A database migration script over 50,000 records, written with one elegant line of modern async code.
- Problem: await Promise.all(records.map(processRecord)) set the concurrency to N = 50,000; the database crashed under 500 concurrent connections and the script took 8 hours.
- Change: Three fixes, each deciding the concurrency shape explicitly: a concurrency cap (p-limit), Promise.allSettled so one failure does not kill the batch, and streaming with for-await-of instead of loading 500 MB into memory.
- Measured result: 10,000 operations: unbounded Promise.all 2 min but 1.2 GB of in-flight promises; cap of 10: 8 min, 200 MB; batched loops of 100: 6 min, 50 MB. Batching beat the small cap on both time and memory.
- Transferable rule: Promise.all is for small, independent, non-shared targets. When N is large or the target is shared, the concurrency cap is a design decision: write it in code (batching or a limiter), do not let the syntax default it to N.
- When not to apply: small N against distinct targets; there, Promise.all is exactly right and capping just adds latency.

## JS-17: The async_hooks tax, quantified
- Source: [async-hooks-performance-impact, GitHub (Benedikt Meurer)](https://github.com/bmeurer/async-hooks-performance-impact) (primary, benchmark code and README results)
- Context: The Node.js diagnostics debate (nodejs/diagnostics#124) over the cost of async_hooks, measured by a V8 team member using the Bluebird benchmarks and the Wikipedia stream benchmark, Node 8.9.4 and 9.4.0.
- Problem: Observability tooling (tracers, APMs, log correlation) hooks every async resource; nobody had isolated what even a no-op hook costs.
- Change: Run promise-heavy benchmarks with no hook, with an empty init hook that does nothing, and with all hooks (init, before, after, destroy, promiseResolve).
- Measured result: An empty init hook alone: doxbee 226 to 383 ms (+69 percent), parallel 924 to 1,380 ms (+49 percent), Wikipedia 993 to 2,025 ms (~2x). All hooks slightly worse (440/1,488/2,109 ms). A real framework (hapi) served 6,027 vs 9,024 req/s with the hook, about a third less throughput.
- Transferable rule: Instrumentation over async code is not free: its cost scales with async volume, which is exactly the hot path. Measure tracer overhead in production-like load before adopting one, and revisit the measurement when the runtime changes.

## JS-18: What the virtual DOM costs per node, measured against direct DOM
- Source: [Million.js: A Fast Compiler-Augmented Virtual DOM for the Web (arXiv:2202.08409, accepted at ACM SAC 2023)](https://arxiv.org/abs/2202.08409) (primary, peer-reviewed with published benchmark tables)
- Context: A Chrome Devtools Performance benchmark that adds 5,000 DOM nodes consecutively, comparing four implementations: direct DOM updates; Delta rendering (a compiler-batched React compatibility layer); keyed rendering; default virtual DOM rendering. Chrome 94. Plus the Wyze Web View production app (Next.js, live camera feeds, thousands of unique sessions daily).
- Problem: The virtual DOM render-and-diff cycle pays for the whole re-rendered subtree on every change; the paper isolates what that costs per node against direct DOM manipulation in the same harness.
- Change: Benchmark direct DOM updates against three virtual-DOM-family strategies, then migrate the production React app to the compiler-augmented compatibility layer.
- Measured result: Node append: direct DOM 149 ms, Delta rendering 172 ms (15% longer), keyed rendering 4,022 ms, virtual DOM rendering 4,036 ms (the paper reports +2,247% vs direct; the ratio is about 27x). The batched layer was 24 times faster than default virtual DOM rendering. The abstract reports 133 to 300% faster rendering against popular virtual DOM libraries and 2,347% faster load. Wyze Web View: total compute 10,126 to 6,571 ms (35.11% faster), scripting 7,497 to 1,650 ms; a ten-user informal study reported faster loads.
- Transferable rule: The DOM itself is fast; reconciliation between your description and the DOM is the cost. Compiler precomputation (batching, skipping static regions) buys back most of the diff cost without giving up the declarative model.
- When not to apply: the paper benchmarks one author library against its own compatibility layer; read the deltas as evidence about the mechanism (diffing cost), not as a library ranking.

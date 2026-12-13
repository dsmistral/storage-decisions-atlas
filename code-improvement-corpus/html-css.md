successfully downloaded text file (SHA: 59977d543552add643c986c344a3f29752b4033e)successfully downloaded text file (SHA: 107cd6900bb8db5d0f37b9af45004b78dfaea16b)# HTML/CSS/Web platform cases

## WEB-01: Vodafone: 31% better LCP, 8% more sales
- Source: [Vodafone: A 31% improvement in LCP increased sales by 8%](https://web.dev/case-studies/vodafone) (primary)
- Context: Vodafone's e-commerce site, A/B tested.
- Problem: Slow Largest Contentful Paint on landing pages.
- Change: Core Web Vitals program: optimized images, resource loading order, server response; measured with lab and field data.
- Measured result: 31% LCP improvement, 8% more sales (A/B tested), plus visit-rate gains.
- Transferable rule: LCP improvements have directly measurable revenue effects; treat web performance as a conversion project with A/B tests.

## WEB-02: Rakuten 24: Core Web Vitals and revenue
- Source: [How Rakuten 24's investment in Core Web Vitals increased revenue per visitor by 53.37% and conversion rate by 33.13%](https://web.dev/case-studies/rakuten) (primary)
- Context: Rakuten 24 (e-commerce), post-CWV-rollout measurement.
- Problem: Poor Core Web Vitals.
- Change: CWV optimization across LCP/INP/CLS.
- Measured result: +53.37% revenue per visitor, +33.13% conversion rate for visitors with good CWVs (per the study's methodology).
- Transferable rule: The business case for web performance is quantified in first-party studies; use these when arguing for performance work.

## WEB-03: Telegraph: fixing CLS from ads and embeds
- Source: [Improving Cumulative Layout Shift at Telegraph Media Group](https://web.dev/case-studies/telegraph) (primary)
- Context: News publisher where ad slots and embeds inject content late.
- Problem: Late-loading ads and iframe content shifted the page (CLS).
- Change: Reserve space for dynamic content up front (fixed-size slots), set dimensions on media.
- Measured result: Substantial CLS improvement without losing ad revenue; figures in the case study.
- Transferable rule: Most CLS comes from unreserved space for late content; fix by reserving geometry, not by delaying content.

## WEB-04: Browser-level image lazy loading
- Source: [Browser-level image lazy loading for the web](https://web.dev/articles/browser-level-image-lazy-loading) (primary); follow-up on over-use: [The performance effects of too much lazy loading](https://web.dev/articles/lcp-lazy-loading) (primary)
- Context: Chrome's built-in `loading="lazy"` for images and frames.
- Problem: Pages shipped JS-based lazy-loading libraries for behavior browsers now do natively; also, lazy-loading the LCP image delays it.
- Change: Use native `loading="lazy"` below the fold; never lazy-load the LCP element.
- Measured result: Chrome measured meaningful data savings for users on constrained networks (figures in the article); the follow-up quantifies the LCP damage of over-lazy-loading.
- Transferable rule: Prefer platform features over JS reimplementations, and know the failure mode: lazy loading helps bandwidth, hurts LCP when applied to the hero image.

## WEB-05: Web font loading measured
- Source: [Case Study - Analyzing Web Font Performance](https://www.keycdn.com/blog/web-font-performance) (secondary); guide: [Optimize web fonts](https://web.dev/learn/performance/optimize-web-fonts) (primary)
- Context: Any site using web fonts.
- Problem: Fonts block text rendering; every font file delays first paint of styled text.
- Change: `font-display: swap` / `optional`, subsetting, WOFF2, preload of critical fonts.
- Measured result: Case study shows per-change effects on render timing.
- Transferable rule: Fonts are a rendering-blocker class of their own; the fix set is small and standard (subset, WOFF2, preload, font-display).

## WEB-06: `content-visibility` for cheap rendering
- Source: [content-visibility (CSS-Tricks explainer)](https://css-tricks.com/almanac/properties/c/content-visibility/) (secondary); guide: [Optimize rendering with content-visibility](https://joanleon.dev/en/content-visibility/) (secondary)
- Context: Long pages (feeds, comment threads, documentation).
- Problem: Browsers lay out and paint the whole document even offscreen.
- Change: `content-visibility: auto` plus `contain-intrinsic-size` on offscreen sections so the engine skips rendering work until needed.
- Measured result: Large rendering-work reductions on long pages; figures in the linked analyses.
- Transferable rule: CSS containment lets you opt sections out of rendering cost with two lines; the cheapest performance fix in this corpus.

## WEB-07: Figma: WebAssembly cut load time 3x
- Source: [WebAssembly cut Figma's load time by 3x](https://www.figma.com/blog/webassembly-cut-figmas-load-time-by-3x/) (primary)
- Context: Figma's C++ graphics engine running in the browser.
- Problem: Shipping the engine as asm.js downloads was parse/compile-heavy and slow to load.
- Change: Compile the C++ core to WebAssembly with streaming compilation, benefiting from caching and faster decode.
- Measured result: ~3x faster load times.
- Transferable rule: For compute-heavy web apps, WASM is a load-and-runtime win when the code is already C++; it removed Figma's biggest performance wall.

## WEB-08: Figma faster: interaction performance
- Source: [Figma faster](https://www.figma.com/blog/figma-faster/) (primary)
- Context: Follow-up optimization program at Figma.
- Problem: Loading, dragging, and zooming were slow on large files.
- Change: Sustained program of profiling and targeted fixes across the WASM/JS/rendering layers.
- Measured result: Up to 3x faster on those interactions.
- Transferable rule: Big web-app speedups come in campaigns (measure, fix the top cost, repeat), not single fixes.

## WEB-09: Pinterest PWA rebuild
- Source: [A Pinterest Progressive Web App Performance Case Study](https://medium.com/dev-channel/a-pinterest-progressive-web-app-performance-case-study-3bd6ed2e6154) (primary)
- Context: Pinterest rebuilt their mobile web experience as a PWA.
- Problem: Slow, heavy mobile web experience compared to native.
- Change: PWA rebuild with performance budgets, code-splitting, image optimization, and server-side rendering.
- Measured result: Reported increases in engagement and ad revenue (figures in the post).
- Transferable rule: Sometimes the biggest "optimization" is a rebuild of the front-end architecture against a performance budget, with business metrics tracked from day one.

## WEB-10: Modern image formats measured across browsers
- Source: [Web Image Formats: Assessment of Their Real-World Usage and Performance across Popular Web Browsers (arXiv:2310.00788)](https://ar5iv.labs.arxiv.org/html/2310.00788) (primary paper)
- Context: Empirical cross-browser study of JPEG, WebP, AVIF and related formats on real-world image distributions.
- Problem: Which image format actually saves bytes at acceptable quality, per browser.
- Change: Systematic measurement rather than vendor claims.
- Measured result: WebP/AVIF give substantial byte savings versus JPEG at comparable quality; exact percentages per format and browser are in the paper.
- Transferable rule: Image format choice is the largest single bandwidth lever on image-heavy pages; measure at your own quality targets.

## WEB-11: The Hunt for Rogue Time (startup debugging method)
- Source: [The Hunt for Rogue Time: How we investigated and solved the Chromium snap slow startup problem, Snapcraft](https://snapcraft.io/blog/the-hunt-for-rogue-time-how-we-investigated-and-solved-the-chromium-snap-slow-startup-problem) (primary)
- Context: Chromium packaged as a snap; users reported slow startup.
- Problem: A startup regression with no obvious cause across packaging layers.
- Change: Systematic timing instrumentation layer by layer until the offending work was found and fixed.
- Measured result: Cause identified and fixed; see the post for the method.
- Transferable rule: Performance debugging is archaeology with timestamps: instrument before theorizing, and bisect the timeline, not the codebase.

## WEB-12: Trendyol: INP cut by 50%, +1% click-through rate
- Source: [How Trendyol reduced INP by 50%, resulting in a 1% uplift on click-through rate](https://web.dev/case-studies/trendyol-inp) (primary)
- Context: Trendyol, a large e-commerce platform, front-end INP program.
- Problem: Poor Interaction to Next Paint on search/listing interactions.
- Change: Main-thread work reduction: breaking up long tasks, yielding to the input channel, minimizing re-renders.
- Measured result: 50% INP reduction and a 1% uplift on click-through rate (A/B measurement, per the study).
- Transferable rule: Responsiveness (INP) has its own measured revenue effect, separate from LCP; long-task breakup is the standard fix.

## WEB-13: QuintoAndar: INP cut by 80%, +36% conversions
- Source: [How QuintoAndar reduced INP by 80%, increasing conversions by 36%](https://web.dev/case-studies/quintoandar-inp) (primary)
- Context: QuintoAndar (Brazilian property marketplace), INP program.
- Problem: Sluggish interactions on key funnels.
- Change: INP-focused optimization of the main conversion paths.
- Measured result: 80% INP reduction, 36% more conversions (per the study).
- Transferable rule: The largest INP wins to date come from removing main-thread blocking on conversion-critical pages; measure INP per funnel, not site-wide.

## WEB-14: Netflix per-title encode optimization
- Source: [Per-Title Encode Optimization, Netflix Tech Blog](http://techblog.netflix.com/2015/12/per-title-encode-optimization.html) (primary)
- Context: Netflix's entire video catalog, streaming bandwidth.
- Problem: One-size-fits-all encoding ladders waste bits on easy content and starve complex content.
- Change: Analyze each title's complexity and produce a per-title encoding ladder.
- Measured result: Same or better perceived quality at lower bitrate per title; figures in the post.
- Transferable rule: Uniform default settings are the enemy of bandwidth budgets; tune per workload unit when volume is high enough to amortize the analysis.

## WEB-15: Netflix dynamic optimizer and shot-based encodes
- Source: [Dynamic optimizer: a perceptual video encoding optimization framework](https://netflixtechblog.com/dynamic-optimizer-a-perceptual-video-encoding-optimization-framework-e19f1e3a277f) (primary); [Optimized shot-based encodes: Now Streaming](https://netflixtechblog.com/optimized-shot-based-encodes-now-streaming-4b9464204830) (primary)
- Context: Netflix encoding pipeline, successor to per-title optimization (WEB-14).
- Problem: Even per-title ladders waste bits within shots: static scenes need far fewer bits than action.
- Change: Shot-level analysis with a closed-loop optimizer that re-encodes shots until perceptual quality targets are met with minimal bits.
- Measured result: Additional bitrate savings at equal or better perceptual quality; figures in the posts.
- Transferable rule: Refine the unit of optimization one level down when the coarse unit stops yielding (title → shot); the same cascade pattern applies to caches, encodes, and batching.

## WEB-16: Yahoo! JAPAN News: CLS fixes, +15% page views per session
- Source: [How CLS optimizations increased Yahoo! JAPAN News's page views per session by 15%](https://web.dev/case-studies/yahoo-japan-news) (primary); stat summary: [wpostats](https://wpostats.com/2021/03/11/yahoo-japan-pageviews-cls/) (secondary)
- Context: Yahoo! JAPAN News, a high-traffic news portal.
- Problem: Layout instability from late-loading content hurt the reading experience.
- Change: CLS optimizations on the article template (reserving space, stable layout).
- Measured result: CLS reduced by 0.2; URLs flagged as poor in Search Console down 98%; page views per session +15.1%; session duration +13.3%; bounce rate down 1.72 percentage points.
- Transferable rule: Layout stability drives engagement metrics directly, not just "performance scores"; the fix pattern (reserve geometry early) is cheap relative to the measured payoff.

## WEB-17: Yahoo! JAPAN News: back/forward cache, +9% revenue on mobile
- Source: [Back/forward cache helped Yahoo! JAPAN News increase revenue by 9% on mobile](https://web.dev/case-studies/yahoo-japan-news-bfcache) (primary)
- Context: Same property as WEB-16; the browser back/forward flow.
- Problem: Returning to the news list via back button reloaded the page from scratch.
- Change: Made the site bfcache-compatible (no uncacheable response headers, no unload handlers breaking it, tests for the cache).
- Measured result: 9% more mobile revenue from the back/forward flow (per the study).
- Transferable rule: Navigation-type optimizations (bfcache) are among the cheapest wins in the platform because the browser does the work; audit for unload handlers and cache-hostile headers.

## WEB-18: Layout shifts caused by web fonts, measured and fixed
- Source: [Fixing layout shifts caused by web fonts, Vincent Bernat](https://vincent.bernat.ch/en/blog/2024-cls-webfonts) (primary)
- Context: A personal/site-scale investigation of font-induced CLS with instrumented measurement.
- Problem: Web fonts swap in late and shift text layout; the default fallback metrics rarely match the web font.
- Change: Combine `font-display` options with metric overrides (`size-adjust`, `ascent-override`, etc.) and measure the actual shift per strategy.
- Measured result: Demonstrates which combination eliminates font-induced layout shift; figures and method in the post.
- Transferable rule: Font CLS is fixable deterministically with fallback-metric overrides; measure the shift per strategy instead of guessing (fills the font-loading gap in WEB-05).

## WEB-19: Next.js TTFB: 800 ms to under 100 ms
- Source: [The Ultimate Guide to improving Next.js TTFB slowness: from 800ms to under 100ms, Catch Metrics](http://www.catchmetrics.io/blog/the-ultimate-guide-to-improving-nextjs-ttfb-slowness-from-800ms-to-less100ms) (secondary)
- Context: A production Next.js site with slow server responses.
- Problem: TTFB around 800 ms blocked every downstream metric (LCP in particular).
- Change: Server-side work reduction: rendering strategy changes, caching layers, and data-fetching fixes.
- Measured result: TTFB reduced from ~800 ms to under 100 ms (per the write-up).
- Transferable rule: TTFB is the gate metric for every LCP win; fix server work first, because client-side optimization cannot compensate for a slow first byte.

## WEB-20: AVIF versus WebP on real photos
- Source: [Stop shipping WebP as your default in 2026: AVIF was 12-43% smaller on every photo we tested](https://dev.to/dev-sahadat/stop-shipping-webp-as-your-default-in-2026-avif-was-12-43-smaller-on-every-photo-we-tested-53h0) (secondary); companion: [AVIF vs WebP vs JPEG in 2026: one photo, same width, real bytes](https://dev.to/dev-sahadat/avif-vs-webp-vs-jpeg-in-2026-one-photo-same-width-real-bytes-35b6) (secondary)
- Context: Systematic re-encoding tests of the same photos across formats at equal visual quality.
- Problem: WebP had become the reflex default; newer formats may do better per byte.
- Change: Measure, don't assume: re-encode a photo corpus to WebP and AVIF and compare bytes at matched quality.
- Measured result: AVIF 12-43% smaller than WebP on every tested photo (per the write-up).
- Transferable rule: Defaults age; re-benchmark the "obvious" choice (here, WebP) against the current state of the art periodically, and let `<picture>` serve the winner per browser (extends WEB-10).

## WEB-21: Cloudflare Speed Week: network performance updates
- Source: [Network performance update: Speed Week 2023, Cloudflare Blog](https://blog.cloudflare.com/speed-week-2023-network-performance-update/) (primary); ongoing series: [Network Performance Update: Birthday Week 2025](https://blog.cloudflare.com/network-performance-update-birthday-week-2025/) (primary)
- Context: Cloudflare measures its global network latency (p50/p90/p95 by region and country) and publishes the numbers around each improvement program.
- Problem: Network round-trip latency across a planet-scale edge.
- Change: Incremental protocol and routing improvements (TLS handshake changes, connection coalescing, PGO-built proxies like RS-04), each validated against the same published dashboards.
- Measured result: Recurring measured drops in global latency and TTFB; figures in each update.
- Transferable rule: Public, persistent dashboards turn performance work into an accountability loop; the same few milliseconds, won repeatedly and measured the same way, compound into a competitive claim (DG-11 applied to a network).

## WEB-22: AV1 at scale: Meta's deployment white paper
- Source: [Video Streaming with the AV1 Video Codec in Mobile Devices, Meta engineering white paper](https://engineering.fb.com/wp-content/uploads/2025/09/Meta-AV1-White-Paper-FINAL.pdf) (primary); industry analysis: [Which Codec Does YouTube Use, Part III, Streaming Learning Center](https://streaminglearningcenter.com/codecs/which-codec-does-youtube-use-part-iii.html) (secondary)
- Context: Meta's video pipeline serving enormous mobile viewing volume; YouTube runs a comparable AV1 program.
- Problem: Legacy codecs (VP9/H.264) leave bitrate savings unclaimed on capable devices.
- Change: Deploy AV1 where hardware/software decode supports it, with per-device fallback ladders.
- Measured result: The white paper reports bitrate savings at equal quality on mobile devices (figures in the paper); YouTube's codec use is analyzed in the secondary piece.
- Transferable rule: Codec adoption is a fleet-coordination problem (encode cost, device decode matrix, fallback ladders), not a single encode decision; the wins are percentage-level bandwidth at identical perceived quality (extends WEB-14/15/20).

## WEB-23: The Web Almanac: performance data for the whole web
- Source: [Performance chapter, Web Almanac 2024, HTTP Archive](https://almanac.httparchive.org/en/2024/performance) (primary); [2025 edition](https://almanac.httparchive.org/en/2025/performance) (primary)
- Context: HTTP Archive's annual state-of-the-web study: lab and field data (Lighthouse, CrUX) across millions of URLs.
- Problem: Individual case studies can mislead; the field needs distribution-level data on Core Web Vitals, INP adoption, and resource weights.
- Change: Continuous crawl infrastructure plus published analysis of CWV pass rates, metric adoption, and the heaviest resources per page.
- Measured result: Year-over-year distributions for every performance metric (figures in the chapters).
- Transferable rule: Benchmark your own site against the web-wide distributions, not against folklore; the Almanac is the reference dataset for what "good" means in practice (the distribution context for WEB-01/02/12/13).

## WEB-24: Faster arXiv: a first-party CDN rollout
- Source: [Faster arXiv with Fastly, arXiv blog](https://blog.arxiv.org/2023/12/18/faster-arxiv-with-fastly/) (primary)
- Context: arXiv, the nonprofit paper repository serving huge PDF traffic worldwide.
- Problem: Slow international downloads for a cache-friendly, mostly-static workload.
- Change: Put a CDN (Fastly) in front with a caching policy tuned to the content; measure download times before/after.
- Measured result: Measurably faster, more reliable global downloads (figures in the post).
- Transferable rule: For static-heavy workloads, the CDN is the single highest-leverage change; the engineering is in the cache policy (what to cache, how long, purge paths), not the setup.

## WEB-25: Twitch: VP9 for esports live streaming
- Source: [How VP9 delivers value for Twitch's esports live streaming, Twitch Blog](https://blog.twitch.tv/en/2018/12/19/how-v-p9-delivers-value-for-twitch-s-esports-live-streaming-35db26f6322f/) (primary)
- Context: Twitch streaming high-motion esports content (the hardest case for video codecs) at scale.
- Problem: H.264 ladders wasted bitrate on fast-motion gameplay at fixed quality.
- Change: VP9 encoding for esports channels within the existing delivery pipeline.
- Measured result: Bitrate savings at equal or better quality for the esports workload (figures in the post).
- Transferable rule: Codec gains are content-dependent; the highest-motion content yields the largest wins, so segment your catalog by difficulty before choosing encodes (the per-title idea of WEB-14 applied to live).

## WEB-26: Page weight and fonts: the web-wide distributions
- Source: [Page Weight chapter, Web Almanac 2025, HTTP Archive](https://almanac.httparchive.org/en/2025/page-weight) (primary); [Fonts chapter, Web Almanac 2025](https://almanac.httparchive.org/en/2025/fonts) (primary)
- Context: HTTP Archive's annual measurements across millions of sites (the resource-level companion to WEB-23).
- Problem: "How heavy is too heavy?" needs distributions, not anecdotes: median/percentile page weight, image and font usage, format adoption.
- Change: Continuous measurement and published year-over-year analysis of what pages actually ship.
- Measured result: Distribution data for total page weight and per-resource-type bytes, including web-font usage rates (figures in the chapters).
- Transferable rule: Set performance budgets from the distributions (where your page sits vs the median and the fast tail), and re-check yearly; the "typical page" drifts, and so should your budgets (the data anchor for WEB-05/10/18).

## WEB-27: WordPress to Astro migrations: real-site numbers
- Source: [Astro vs WordPress: A Performance Comparison After Migrating My Blog](https://mfyz.com/wordpress-to-astro-migration-performance-comparison/) (secondary); [WordPress vs Astro: how one rebuild took our mobile score from 60 to 100](https://www.crouchendmedia.co.uk/articles/wordpress-vs-astro) (secondary)
- Context: Two independent practitioners publishing before/after measurements of content-site rebuilds.
- Problem: WordPress content sites carry plugin weight, render-blocking assets, and server-render-everything overhead.
- Change: Rebuild as static-first Astro sites (islands only where interactivity exists, cf. JS-08/JS-09).
- Measured result: One documented rebuild moved the mobile Lighthouse score from 60 to 100; the other documents per-metric before/after values (figures in the posts).
- Transferable rule: For content sites, shipping zero JavaScript by default is the whole optimization; the islands model makes the "interactive budget" explicit and measurable.

## WEB-28: Wikimedia's Thumbor: on-demand image thumbnailing at encyclopedia scale
- Source: [The journey to Thumbor, part 3: Development and deployment strategy, Wikimedia Diff](https://diff.wikimedia.org/2017/12/09/thumbor-journey-development-deployment-strategy/) (primary)
- Context: Wikimedia Commons, one of the largest image collections on the web, replacing a bespoke thumbnail pipeline.
- Problem: A custom thumbnailer had become a maintenance burden; every new format or operation required in-house work.
- Change: Migrate to Thumbor (open-source on-demand image service) with a staged deployment strategy across wikis.
- Measured result: Deployment-level: the series documents the migration path and operational outcomes (details in the post series).
- Transferable rule: Image pipelines are a build-vs-buy decision with a third option: adopt a proven open service and spend engineering on the deployment/caching strategy instead of the transforms (pairs with WEB-10/20/22 on format economics).

## WEB-29: Container queries in an existing design system: bake-in failed, opt-in won
- Source: [Opting in to CSS container queries for an existing design system, Hey Georgie](https://hey.georgie.nu/container-queries-existing-design-system/) (primary, first-party by the design system's maintainer)
- Context: An established design system (cmds- prefix components, React usage) adopting container queries about a year after cross-browser support.
- Problem: Components needed to adapt to their container (a banner: center text, stack icon above text, drop the thick border on narrow containers), but retrofitting queries into a system that consumers already use risks breaking existing layouts.
- Change: First attempt embedded container query code inside the components themselves; that broke whenever a component sat inside a flexbox parent without an explicit width (the container collapsed), forcing consumers to patch parents. Final design: container queries are opt-in - components ship a named container convention (cmds-contain-banner, cmds-contain-toast), consumers add container-name/container-type on a wrapper element of their choosing, and only components that genuinely benefit from adaptation get queries at all.
- Measured result: Decision-level: the bake-in approach was reverted after real breakage in flexbox layouts; the opt-in convention shipped under semantic versioning (the initial mistake forced a major version; later components went out as minor versions).
- Transferable rule: For DP-WEB-5, the media-vs-container choice is also an API-design choice: container queries in a design system should be opt-in and named, because the component cannot know its container's layout contract; reserve queries for components that truly benefit.
- When not to apply: Greenfield systems without existing consumers may bake behavior in, since there is no compatibility surface to break.

## WEB-30: How screen reader users actually navigate: headings first, landmarks rarely
- Source: [Screen Reader User Survey #9, WebAIM](https://webaim.org/projects/screenreadersurvey9/) (primary; 1,568 valid responses, May-June 2021)
- Context: The largest recurring survey of screen reader users; the sample is self-selected and not controlled, as WebAIM states.
- Problem: Which semantic structures do assistive-technology users actually rely on - headings, landmarks, or raw navigation?
- Change: N/A (measurement, not a change).
- Measured result: When finding information on a lengthy page, 67.7% navigate headings first (1,047 of 1,568), vs 13.9% using Find, 8.1% reading through, 7.1% links, 3.2% landmarks; advanced users head-navigate at 76% vs beginners at 41%; 25.6% always/often use landmarks when present, but only 3.2% use them as the primary finding method; heading levels: 52.8% call them "very useful", 32.9% "somewhat useful".
- Transferable rule: For DP-WEB-3, the priority order is measurable: a correct heading hierarchy is the highest-value semantic markup, landmark/sectioning elements are secondary but used when present, and div-soup forfeits the primary navigation mechanism.
- When not to apply: Survey answers describe stated behavior of a self-selected sample; pair with usability testing on your own audience (WEB-16's engagement numbers show the business side of the same structure).

## WEB-31: Is CSS Grid really slower than Flexbox? Measured
- Source: [Is CSS Grid really slower than Flexbox?, Ben Frain](https://benfrain.com/is-css-grid-really-slower-than-flexbox/) (primary measurement, test files published)
- Context: The long-standing folk rule that grid layout is slower than flexbox, tested head to head on the same component.
- Problem: Teams inherit layout-method dogma ("grid is slow") without measuring their own scenario.
- Change: 200 elements (each with a nested icon element), the identical component authored once with flexbox and once with grid (including grid-side width computation via minmax), first-paint timings via the PerformanceObserver paint API over 20+ refreshes in Chrome 127 and Safari 17.6.
- Measured result: Chrome 127: grid 52.75 ms average vs flex 54.84 ms (grid slightly faster). Safari 17.6: flex 14.6 ms vs grid 18.25 ms (flex faster). The two engines disagree; both deltas are small.
- Transferable rule: Rendering performance does not pick the layout method; dimensionality does. Test CSS performance dogma against your own scenario before inheriting it.

## WEB-32: GitHub: shipping more CSS, faster (CSS-in-JS to CSS Modules)
- Source: [Improving site performance by shipping more CSS, The GitHub Blog](https://blog.github.com/engineering/architecture-optimization/improving-site-performance-by-shipping-more-css/) (primary)
- Context: github.com, the Primer design system, 2023-2025: component counts on some pages exploded under CSS-in-JS.
- Problem: Client-side style initialization slowed page loads; server-side rendering slowed as style collection moved on-server; style updates grew out of control with component count.
- Change: Migrated every Primer component to CSS Modules (static stylesheets, no client or server style runtime), behind feature flags with visual-regression snapshots, rolled out gradually; then migrated thousands of sx props across GitHub with wrapper components in a transitional package.
- Measured result: 55 percent less time to server-side render a page; 25 percent less time for page components to initialize (all Primer components migrated by December 2024).
- Transferable rule: A style runtime is per-render cost that scales with component count; static styles move that cost to build time. Banked for a future styling-runtime decision point (adjacent to DP-WEB-8's style-delivery grounding).
## WEB-33: Users do change font size: 3.08% of Internet Archive visitors measured at a non-default root font size
- Source: [Pixels vs. Ems: Users DO Change Font Size, Evan Minto (Internet Archive)](https://medium.com/@vamptvo/pixels-vs-ems-users-do-change-font-size-5cfb20831773) (primary study; fetched via the independent write-up [Users DO Change Font Size, CSS-Tricks](https://css-tricks.com/users-do-change-font-size/) and [Nicolas Hoizey's commentary](https://nicolas-hoizey.com/articles/2018/06/15/users-do-change-font-size/), both quoting the number)
- Context: The Internet Archive instrumented its main site to measure the actual root font size visitors' browsers were set to, asking: how many users browse with a default font size other than the common 16 pixels? This is the population affected when type is sized in px, which ignores the browser font-size preference, versus relative units (rem/em), which track it.
- Problem: The common assumption is that nobody changes the default font size, so sizing type in px is harmless; the number of users whose explicit preference is silently overridden was unmeasured.
- Change: none by itself - this is the measurement that quantifies who px sizing excludes; browser zoom scales px-set text too, but the font-size *preference* is only honored by relative units.
- Measured result: 3.08% of users browsed the main Internet Archive site with a non-default font size - higher than the market share of browsers like Internet Explorer, Edge, or Opera Mini, sizes teams routinely support with dedicated work. Study conclusion: "If 2 to 3% (or more!) of your users are relying on a custom font size, you should know that so you can either support that user preference or make a conscious decision to not support it", noting such users "may be using those sizes to compensate for visual disabilities".
- Transferable rule: for DP-WEB-2, the unit choice decides whether the user's font-size preference exists at all: type and spacing that should scale with it go in rem/em; px is a deliberate, documented exception, not a default.
- When not to apply: browser zoom does scale px-set layouts, so for users who zoom rather than set a preference, px and rem behave alike; the measured difference is exactly the preference-setting population.

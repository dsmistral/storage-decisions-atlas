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

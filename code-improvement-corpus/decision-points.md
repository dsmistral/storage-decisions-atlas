# Language decision points: all the ways, and which when

The per-volume skeleton. Each entry is a capability where a language offers several ways; the volumes teach all of them, then which to choose when, then connect to real-world cases in this corpus. This file is the inventory of decision points with guidance sources; it grows as the volumes are drafted.

Pedagogy note (Feynman-style volumes): each chapter starts from a concrete example the reader can run, shows every way to do the thing side by side, explains WHY each behaves as it does (down to the machine or runtime model), gives the decision rule, and closes by connecting to the measured real-world cases (case IDs) so the rule is grounded in evidence.

Book spines for the volumes (item-based "which way when" companions, cited by title, no URL needed): *Fluent Python* (Ramalho) and *Effective Python* for the Python volume; *Expert C Programming* (van der Linden) and K&R for C; *Effective C++* / *Effective Modern C++* (Meyers) and the C++ Core Guidelines for C++; *JavaScript: The Definitive Guide* (Flanagan) and javascript.info for the JS volume; MDN for HTML/CSS; *Effective Java* (Bloch) for Java; *The Rust Programming Language* (the Book) and *Programming Rust* (Blandy et al.) for Rust.

## Python volume

### DP-PY-1: Running things concurrently: asyncio vs threading vs multiprocessing
- The ways: sequential code; threads (GIL-bound, good for IO); asyncio (single-threaded event loop, great for many sockets); multiprocessing (true parallelism, pays copy/IPC costs); free-threaded 3.13+ builds (new option, PY-11); subinterpreters.
- Decision rule: CPU-bound parallel → processes (or free-threading); many-connection IO → asyncio; modest IO with blocking libraries → threads.
- Guidance: [Asyncio vs Threading vs Multiprocessing, with measurements](https://www.designgurus.io/blog/asyncio-vs-threading-vs-multiprocessing), [When to use each, Techoral](https://techoral.com/python/python-threading-multiprocessing.html), [Stack Overflow: multiprocessing vs multithreading vs asyncio](https://stackoverflow.com/questions/27435284/multiprocessing-vs-multithreading-vs-asyncio)
- Corpus grounding: PY-09 (asyncio 15x), PY-06 (fork/CoW hazards), PY-11 (free-threading), PY-01 (GC/fork interaction)

### DP-PY-2: Building strings: f-strings vs .format() vs %
- The ways: %-formatting (legacy), str.format(), f-strings, template strings, manual concatenation.
- Decision rule: f-strings for readability and speed in normal code; lazy %-args in logging calls (avoid formatting when the level is disabled).
- Guidance: [Python's F-String for String Interpolation, Real Python](https://realpython.com/python-f-strings/)
- Corpus grounding: PY-02 (hot-path thinking), PY-08 (efficiency programs)

### DP-PY-3: Structured records: plain class vs __slots__ vs dataclass vs namedtuple vs attrs vs pydantic
- The ways: plain class (dict-backed), `__slots__` class, dataclass (optionally slotted), namedtuple (tuple-backed), attrs, pydantic (validation), TypedDict (type-only).
- Decision rule: many instances + fixed fields → slots; needs validation at boundaries → pydantic; internal invariants → dataclass; immutable row-like → namedtuple.
- Guidance: [Battle of the Data Containers, Towards Data Science](https://towardsdatascience.com/battle-of-the-data-containers-which-python-typed-structure-is-the-best-6d28fde824e/), [Dataclasses vs Pydantic vs TypedDict vs NamedTuple](https://dev.to/hevalhazalkurt/dataclasses-vs-pydantic-vs-typeddict-vs-namedtuple-in-python-41gg)
- Corpus grounding: PY-04 (`__slots__` 40-60%), RS-02 (per-entry overhead thinking, same lesson)

### DP-PY-4: Runtime choice: CPython vs PyPy vs native extensions
- The ways: CPython (with version upgrades), PyPy (JIT), Cython/C extensions, Rust via PyO3.
- Decision rule: runtime upgrade first (PY-03's ~25% is free); then algorithm/data (PY-02); then native extension of the single hot function.
- Guidance: PY-03/PY-02 cases themselves are the guidance.
- Corpus grounding: PY-02, PY-03, PY-08

## C volume

### DP-C-1: Reporting failure: return codes vs errno vs goto cleanup chains
- The ways: return-code per call, errno + -1 convention, out-parameters, goto cleanup chains for multi-resource functions, setjmp/longjmp (rare).
- Decision rule: with multiple resources to release, a single-exit goto cleanup chain beats nested ifs; match the platform's errno conventions; never mix resource ownership models in one function.
- Guidance: [SEI CERT MEM12-C: goto chain on error](https://wiki.sei.cmu.edu/confluence/display/c/MEM12-C.+Consider+using+a+goto+chain+when+leaving+a+function+on+error+when+using+and+releasing+resources), [goto in C: what Dijkstra meant and when the kernel still uses it](https://flash-gordon.me.uk/c-goto/)
- Corpus grounding: C-02, C-03, C-04 (bounds as the failure frontier)

### DP-C-2: Allocating memory: stack vs heap vs arena
- The ways: automatic (stack), malloc/free per object, pools, arenas/regions (free everything at once), alloca (dangerous).
- Decision rule: lifetime matches scope → stack; many same-lifetime objects → arena; long-lived/shared → heap with a documented owner.
- Guidance: [Untangling Lifetimes: The Arena Allocator, Ryan Fleury](https://www.dgtlgrove.com/p/untangling-lifetimes-the-arena-allocator), [Memory allocators: pool, arena, fragmentation](https://cpp-experience.su/en/performance/memory-allocators/)
- Corpus grounding: DG-08 (data layout beats object design), RS-02 (per-entry constants), CPP-08/09 (allocator swaps)

## C++ volume

### DP-CPP-1: Reporting failure: exceptions vs error codes vs std::expected
- The ways: exceptions (RAII unwind), error codes, std::expected (C++23), Outcome/tl::expected libraries, asserts/aborts for bugs.
- Decision rule: know your build (exceptions may be off, CPP-13); expected/errors for recoverable, common failures; exceptions for rare failures when enabled; abort for invariant violations.
- Guidance: [C++ Error Handling: Exceptions vs std::expected vs Outcome](https://slicker.me/cpp/error_handling.htm), [std::expected in C++23, SoftwareCraft](https://softwarecraft.ch/cpp-std-expected/), [Stack Overflow: when to use std::expected instead of exceptions](https://stackoverflow.com/questions/76460649/when-to-use-stdexpected-instead-of-exceptions)
- Corpus grounding: CPP-13 (exceptions/RTTI off in games), C-05 (bug classes)

### DP-CPP-2: Ownership: raw pointers vs unique_ptr vs shared_ptr/weak_ptr vs references
- The ways: raw owning pointers (legacy/dangerous), unique_ptr (sole owner), shared_ptr + weak_ptr (shared ownership), references/views (non-owning).
- Decision rule: default to unique_ptr; shared_ptr only for genuinely shared lifetimes (and break cycles with weak_ptr); raw pointers only as non-owning views; document ownership at every boundary.
- Guidance: [C++ Core Guidelines (R rules for pointers)](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), [C++ Core Guidelines: Rules for Smart Pointers, modernescpp](https://www.modernescpp.com/index.php/c-core-guidelines-rules-to-smart-pointers/)
- Corpus grounding: C-09 (MiraclePtr: what happens when ownership discipline is enforced mechanically), C-05 (the bug classes this prevents)

## Rust volume

### DP-RS-1: Choosing a string type: String vs &str vs Box<str> vs Cow
- The ways: `&str` (borrowed slice), `String` (owned, growable), `Box<str>` (owned, fixed), `Cow<str>` (clone-on-write), `Arc<str>` (shared).
- Decision rule: parameters take `&str`; owned results are `String`; fixed-size owned text can be `Box<str>` to save the capacity field; shared immutable text `Arc<str>`; avoid copies with `Cow` when usually borrowed.
- Guidance: [String vs &str, Rust FAQ](https://www.rustfaq.org/en/what-is-the-difference-between-string-and-str/), [Understanding when to use String vs str, Rust forum](https://users.rust-lang.org/t/understanding-when-to-use-string-vs-str/103746)
- Corpus grounding: RS-02 (100 TB saved by per-entry structure choices of exactly this kind)

### DP-RS-2: Reporting failure: panic vs Result vs thiserror vs anyhow
- The ways: panic/unwrap (bugs), Result everywhere (libraries), thiserror (derive typed errors for libraries), anyhow (contextful dynamic errors for applications), Box<dyn Error>.
- Decision rule: libraries define typed errors (thiserror); applications are pragmatic (anyhow with context); panic only for invariant violations, never for expected failures.
- Guidance: [Error Handling Patterns, Microsoft Rust training](https://microsoft.github.io/RustTraining/rust-patterns-book/ch10-error-handling-patterns.html), [Structuring and handling errors in Rust, Nick Groenen](https://nick.groenen.me/posts/rust-error-handling/)
- Corpus grounding: RS-01, RS-13 (why the no-panic guarantee matters for hot paths)

## Java volume

### DP-JV-1: Coordinating threads: synchronized vs ReentrantLock vs atomics vs virtual threads
- The ways: synchronized (monitor, simple), ReentrantLock (tryLock/fairness/interruptible), atomic classes (lock-free single variables), concurrent collections, virtual threads (millions of tasks, JV-02/05).
- Decision rule: simple critical sections → synchronized; need timeout/fairness → ReentrantLock; single-variable contention → atomics; many blocking-IO tasks → virtual threads (then audit pinning).
- Guidance: [synchronized vs Lock vs Atomic classes, DEV](https://dev.to/ramthearchitect/java-concurrency-synchronized-vs-lock-vs-atomic-classes-choosing-the-right-synchronization-3lj7), [Synchronized vs ReentrantLock, AlgoMaster](https://algomaster.io/learn/concurrency-interview/java-synchronized-vs-reentrantlock)
- Corpus grounding: JV-02, JV-05, JV-08 (pinning and its fixes), JV-06 (less locking in the hot path)

### DP-JV-2: Building strings: String concat vs StringBuilder vs StringBuffer
- The ways: `+` concatenation (fine in simple cases, terrible in big dynamic loops), StringBuilder, StringBuffer (legacy, synchronized), String.join/format.
- Decision rule: default `+` for readability; StringBuilder when building in a loop with unknown iterations; StringBuffer only for legacy shared use.
- Guidance: [String Performance Hints, Baeldung](https://www.baeldung.com/java-string-performance), [Why is StringBuilder much faster than String, Stack Overflow](https://stackoverflow.com/questions/22439177/why-is-stringbuilder-much-faster-than-string)
- Corpus grounding: JV-03 (allocation-rate doctrine)

## JavaScript volume

### DP-JS-1: Asynchrony: callbacks vs promises vs async/await
- The ways: callbacks (error-first), promises (composable, then/catch), async/await (sync-looking), event emitters, streams.
- Decision rule: async/await for top-down logic; promises for concurrency combinators (all/race/allSettled); raw callbacks only at the lowest level or for event subscriptions.
- Guidance: [Using promises, MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises), [How to use promises, MDN Learn](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Promises)
- Corpus grounding: JS-01 (what the optimizer can keep optimized), JS-02 (move work off the JS thread)

## HTML/CSS volume

### DP-WEB-1: Page layout: flexbox vs grid vs floats/positioning
- The ways: flexbox (one-dimensional), grid (two-dimensional), floats (legacy flow), absolute positioning, multi-column.
- Decision rule: content-driven rows/lines → flexbox; deliberate two-dimensional layouts → grid; they compose (grid for the page, flex for components).
- Guidance: [Relationship of grid layout to other layout methods, MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Relationship_with_other_layout_methods), [Relationship of flexbox to other layout methods, MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout/Relationship_with_other_layout_methods)
- Corpus grounding: WEB-03 (reserved geometry prevents CLS)

### DP-WEB-2: Sizing units: px vs em vs rem vs vh/vw vs ch
- The ways: px (absolute), em (relative to element), rem (relative to root), vh/vw (viewport), ch (character width), %.
- Decision rule: rem for type scale and spacing (user-zoom friendly), px only for hairlines/shadows, viewport units for full-screen composition, em for component-relative padding.
- Guidance: [CSS Units: when to use rem, em, px, freecodecamp](https://www.freecodecamp.org/news/css-units-when-to-use-each-one/), [CSS Units Guide, Saeloun](https://blog.saeloun.com/2024/07/22/css-units/)
- Corpus grounding: WEB-18 (font metrics and fallbacks), WEB-03 (stable geometry)

### DP-WEB-3: Markup semantics: div vs section vs article vs nav
- The ways: generic div/span vs landmark/sectioning elements (header, nav, main, article, section, aside, footer) vs lists/tables used correctly.
- Decision rule: every container should answer "what is this?"; if the answer is "a box," use div; landmarks give accessibility and SEO for free.
- Guidance: [<article>, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/article), [<section>, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section), [Structuring documents, MDN Learn](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents)
- Corpus grounding: WEB-16 (news-article structure and engagement)

### DP-WEB-4: Images: format, sizing, loading
- The ways: JPEG/WebP/AVIF choice, `<picture>` per-browser serving, `loading="lazy"`, width/height for CLS, srcset for DPR.
- Decision rule: AVIF/WebP where supported (WEB-20), lazy below the fold only (WEB-04), always set intrinsic dimensions (WEB-03).
- Guidance: WEB-10/20 case sources plus [Optimize LCP, web.dev](https://web.dev/articles/optimize-lcp)
- Corpus grounding: WEB-04, WEB-10, WEB-20, WEB-28

### DP-PY-5: Managing dependencies: pip + venv vs Poetry vs uv vs conda
- The ways: pip + venv + requirements.txt (baseline), pip-tools (locked), Poetry (project + lock), uv (Rust-speed, replaces pip/venv/pip-tools workflows), conda/mamba (non-Python deps).
- Decision rule: libraries → pip + constraints; applications → a lockfile tool (uv or Poetry); scientific stacks with native deps → conda family.
- Guidance: [Python Dependency Management in 2026, Cuttlesoft](https://cuttlesoft.com/blog/2026/01/27/python-dependency-management-in-2026/), [uv vs pip vs Poetry, DEV](https://dev.to/amareswer/uv-vs-pip-vs-poetry-which-python-package-manager-1f57)
- Corpus grounding: PY-03/PY-11 (runtime upgrades are only cheap if environments are reproducible)

### DP-PY-6: Polymorphism: duck typing vs ABC vs typing.Protocol
- The ways: duck typing (no declaration), ABCs (nominal, registered inheritance), typing.Protocol (structural, static-checkable), runtime isinstance checks against Protocol.
- Decision rule: internal code → duck typing + type hints; public extension seams → Protocol (checks without inheritance); when you need shared behavior implementation → ABC.
- Guidance: [Abstract Base Classes and Protocols, Justin A. Ellis](https://jellis18.github.io/post/2022-01-11-abc-vs-protocol/), [Python Protocols: Leveraging Structural Subtyping, Real Python](https://realpython.com/python-protocol/)
- Corpus grounding: PY-05 (gradual typing program at Dropbox)

## C volume (continued)

### DP-C-3: Choosing integer types: int vs fixed-width vs size_t
- The ways: plain int/long (implementation-defined widths), stdint.h exact-width types (int32_t...), least/fast variants, size_t for sizes, ptrdiff_t for differences, char for bytes.
- Decision rule: sizes and indices → size_t; serialized/exact formats → stdint exact types; general arithmetic → int with known range checks; never assume widths (INT00-C).
- Guidance: [SEI CERT INT01-C: use size_t for sizes](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/recommendations/integers-int/int01-c/), [CERT INT rules index](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/recommendations/integers-int/)
- Corpus grounding: C-04/C-07 (integer/bounds mistakes are the CVE engine)

## C++ volume (continued)

### DP-CPP-3: Choosing a container: vector vs list vs deque vs set/map
- The ways: vector (contiguous, default), deque (stable ends), list/forward_list (stable iterators, node-based), set/map (ordered), unordered_map/set (hashed), plus the hash-table redesigns of CPP-03/04.
- Decision rule: default vector; measure before choosing anything else; node containers only for iterator/pointer stability or splice needs; map types by lookup pattern.
- Guidance: [Choosing the Right Container: Sequential Containers, Embedded Artistry](https://embeddedartistry.com/blog/2017/09/11/choosing-the-right-container-sequential-containers/), [STL Containers: vector, list, deque, Stack Overflow](https://stackoverflow.com/questions/9650254/stl-containers-difference-between-vector-list-and-deque)
- Corpus grounding: CPP-03, CPP-04 (hash table redesigns), DG-08 (cache locality)

### DP-CPP-4: Passing strings: const char* vs const std::string& vs std::string_view
- The ways: const char* (C interop, null-terminated), const std::string& (owns nothing, forces a string to exist), std::string_view (non-owning slice, no null guarantee), std::string by value (owning).
- Decision rule: read-only parameters → string_view (with lifetime discipline); C APIs → const char*; store → std::string by value/move.
- Guidance: [When should I use string_view in an interface, Software Engineering Stack Exchange](https://softwareengineering.stackexchange.com/questions/364093/when-should-i-use-string-view-in-an-interface), [When would I pass const& std::string instead of string_view, Stack Overflow](https://stackoverflow.com/questions/39564457/when-would-i-pass-const-stdstring-instead-of-stdstring-view)
- Corpus grounding: DP-RS-1's Rust mirror; RS-02 (per-object overhead)

## Rust volume (continued)

### DP-RS-3: Choosing an async runtime: tokio vs async-std vs smol vs embedded (Embassy)
- The ways: tokio (batteries, industry default), async-std (stdlib-flavored), smol (minimal, composable), Embassy (no_std embedded).
- Decision rule: networked services → tokio (ecosystem gravity: RS-16); tiny/embedded → Embassy; libraries → runtime-agnostic where possible.
- Guidance: [Rust Async Runtimes: Tokio vs async-std vs smol, Rustify](https://rustify.rs/articles/rust-async-runtimes-tokio-vs-async-std-2026), [Tokio vs async-std vs smol for network programming, MatterAI](https://www.matterai.so/guides/rust-networking-tokio-vs-async-std-vs-smol-for-async-network-programming)
- Corpus grounding: RS-12 (Tokio scheduler redesign), RS-16 (production tuning), RS-17 (Embassy stable)

### DP-RS-4: Interior mutability: Cell vs RefCell vs Mutex vs RwLock
- The ways: Cell (Copy types, single-thread), RefCell (runtime borrow checking, single-thread), Mutex/RwLock (thread-safe), atomics (lock-free numbers), once_cell/LazyLock (init-once).
- Decision rule: borrow rules are the program's truth; reach for interior mutability only at documented boundaries (shared state machines, caches); across threads → Mutex/atomics; prefer compile-time errors over runtime panics.
- Guidance: [RefCell and the Interior Mutability Pattern, The Rust Book](https://doc.rust-lang.org/book/ch15-05-interior-mutability.html), [std::cell module docs](https://doc.rust-lang.org/std/cell/)
- Corpus grounding: RS-03 (parallelism made safe by ownership), RS-16 (blocking-call audits)

### DP-RS-5: Iteration: index loops vs for-in iterators vs iterator adapters
- The ways: while/index loops, for-in over ranges, iterator adapters (map/filter/fold), into_iter/iter/iter_mut choices.
- Decision rule: iterators are zero-cost (the Rust Book's own measurement) and safer (no index bugs); drop to index loops only when the algorithm genuinely needs indices.
- Guidance: [Comparing Performance: Loops vs. Iterators, The Rust Book](https://doc.rust-lang.org/book/ch13-04-performance.html), [Zero-cost abstractions: for-loop vs iterators, Stack Overflow](https://stackoverflow.com/questions/52906921/zero-cost-abstractions-performance-of-for-loop-vs-iterators)
- Corpus grounding: RS-12 (scheduler internals are hand-tuned; the API layer stays zero-cost)

## Java volume (continued)

### DP-JV-3: Absence: null vs Optional vs sentinel vs exceptions
- The ways: return null (NPE minefield), Optional<T> return types, sentinels (-1, empty string), throw, default values.
- Decision rule: Optional for return types of getters that may find nothing (never for fields/params); throw for impossible states; avoid null as a value in new APIs.
- Guidance: [Guide To Java Optional, Baeldung](https://www.baeldung.com/java-optional), [Optional vs null, Stack Overflow](https://stackoverflow.com/questions/28746482/optional-vs-null-what-is-the-purpose-of-optional-in-java-8)
- Corpus grounding: JV-03 (allocation discipline includes not allocating wrappers in hot loops)

### DP-JV-4: Data carriers: class vs record vs Lombok
- The ways: hand-written final class, record (concise, transparent, shallowly immutable), Lombok (annotation-generated), builder patterns.
- Decision rule: records for transparent data aggregates; Lombok when you need mutability/inheritance conveniences and accept annotation processing; hand-rolled when the invariant logic is the point.
- Guidance: [Java Record vs Lombok, Baeldung](https://www.baeldung.com/java-record-vs-lombok), [Lombok vs Java Records: when to use which, DEV](https://dev.to/shubham_bhati/lombok-vs-java-records-when-to-use-which-in-2026-18c3)
- Corpus grounding: JV-03 (fewer objects, clearer lifetime), DP-PY-3's mirror

### DP-JV-5: Bulk processing: streams vs loops vs parallel streams
- The ways: for/enhanced-for loops, sequential streams, parallel streams, primitive streams.
- Decision rule: readability first (streams for transformations, loops for side-effecting iteration); parallel streams only for large, CPU-bound, split-friendly work, so measure (they can be slower).
- Guidance: [Streams vs Loops in Java, Baeldung](https://www.baeldung.com/java-streams-vs-loops), [When to Use a Parallel Stream in Java, Baeldung](https://www.baeldung.com/java-when-to-use-parallel-stream)
- Corpus grounding: JV-03/JV-04 (measure, and know where allocation goes)

## JavaScript volume (continued)

### DP-JS-2: Module systems: ESM vs CommonJS
- The ways: ESM (static, tree-shakeable, standard), CommonJS (Node legacy, dynamic require), UMD (universal legacy), dynamic import().
- Decision rule: new code → ESM everywhere (browsers and modern Node); CommonJS only for legacy interop; dynamic import for code-splitting (JS-06).
- Guidance: [CommonJS vs ES Modules, Better Stack](https://betterstack.com/community/guides/scaling-nodejs/commonjs-vs-esm/), [ESM vs CommonJS migration guide, SitePoint](https://www.sitepoint.com/esm-vs-commonjs-node-migration-guide/)
- Corpus grounding: JS-06 (bundle size: static imports enable tree-shaking)

### DP-JS-3: App state: lifting state vs context vs signals vs stores (Redux/Zustand/Jotai)
- The ways: component-local state, lifted props, Context (low-frequency global values), external stores (Redux Toolkit, Zustand, Jotai), signals (fine-grained, JS-09), server-state caches (React Query style).
- Decision rule: local by default; lift or compose before globalizing; Context for rarely-changing globals; external stores when many components subscribe to fast-changing state; signals where update cost dominates.
- Guidance: [When to Use Context, Redux, or Zustand, DEV](https://dev.to/johnschibelli/advanced-state-management-in-react-when-to-use-context-redux-or-zustand-kgo), [State Management in 2025: Context, Redux, Zustand, or Jotai, DEV](https://dev.to/hijazi313/state-management-in-2025-when-to-use-context-redux-zustand-or-jotai-2d2k)
- Corpus grounding: JS-07 (compiler memoization), JS-09 (signals vs VDOM), JS-02 (bridge traffic)

## HTML/CSS volume (continued)

### DP-WEB-5: Responsive design: media queries vs container queries
- The ways: media queries (viewport-based), container queries (component-based), fluid layout (clamp/units), and their combination.
- Decision rule: page-level breakpoints → media queries; reusable components that adapt to their slot → container queries (the modern default for design systems).
- Guidance: [Media Queries vs Container Queries, freecodecamp](https://www.freecodecamp.org/news/media-queries-vs-container-queries/), [Stop Treating Container Queries Like Traditional Media Queries, Smashing Magazine](https://www.smashingmagazine.com/2026/09/stop-treating-css-container-queries-traditional-media-queries/)
- Corpus grounding: DP-WEB-1/2 composition; WEB-03 (stable geometry at every width)

### DP-WEB-6: Responsive images: srcset/sizes vs picture vs lazy loading
- The ways: srcset + sizes (resolution switching), picture (art direction/format switching, WEB-20), loading=lazy (WEB-04), fetchpriority, width/height (CLS).
- Decision rule: same image, many resolutions → srcset; different crops/formats → picture; below-fold → lazy; hero → fetchpriority high and never lazy.
- Guidance: [Using responsive images in HTML, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images), [<picture>, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture)
- Corpus grounding: WEB-04, WEB-10, WEB-20, WEB-24, WEB-28

successfully downloaded text file (SHA: 2940765327c33f3991b206cbba66d3bed586065e)successfully downloaded text file (SHA: 353f7afccabdaaa991b2b27a17383e54368c8b4a)successfully downloaded text file (SHA: b2bf5c3636c1da7d1777c4d9f95fd3506a25e86b)successfully downloaded text file (SHA: f9736670d0303f89ae77388db0ee9282431daa87)successfully downloaded text file (SHA: 6b066fd39e66753ebd0a8e3fa454b6feb1eddc13)successfully downloaded text file (SHA: b7e276544368f72449deb5f91a1213f31dbd832d)successfully downloaded text file (SHA: 12f558b0e41fc2e0fbf700595553e738fbc17954)successfully downloaded text file (SHA: 24e342736c175144226c5cfa98ded26d3fc2cbe2)successfully downloaded text file (SHA: 3cae3e91f5365afa151ae11059046b55960d82a7)successfully downloaded text file (SHA: aae7a6b5d3f190ea5584443dedcb438050943a97)successfully downloaded text file (SHA: b7765dfdbc50231a009c68a6515dd1a48c86def0)# Language decision points: all the ways, and which when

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
- Corpus grounding: PY-04 (slots 40-60%), PY-15 (Pydantic v2: 5x faster boundary validation), RS-02 (per-entry constants, same lesson)

### DP-PY-4: Runtime choice: CPython vs PyPy vs native extensions
- The ways: CPython (with version upgrades), PyPy (JIT), Cython/C extensions, Rust via PyO3.
- Decision rule: runtime upgrade first (PY-03's ~25% is free); then algorithm/data (PY-02); then native extension of the single hot function.
- Guidance: PY-03/PY-02 cases themselves are the guidance.
- Corpus grounding: PY-03 (free ~25% upgrade), PY-02 (algorithm first), PY-08 (runtime as a knob: GC tuning), PY-15 (Rust core 5x), PY-13 (compiled-language tooling), PY-11 (re-evaluate workarounds as the runtime evolves); First-party measured: [PyPy Speed Center](https://speed.pypy.org/) PyPy3.12 3.3x geometric mean vs CPython; [PyPy performance](https://www.pypy.org/performance.html) C-extension caveat, tune-algorithms-first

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
- Corpus grounding: C-13 (arena vs malloc at 1M allocations: 10.4x alloc, ~358,000x bulk free), CPP-20 (frame benchmark: arena 9.6x vs malloc, pmr 3.8x), DG-08 (data layout beats object design), RS-02 (per-entry constants), CPP-08/09 (allocator swaps)

## C++ volume

### DP-CPP-1: Reporting failure: exceptions vs error codes vs std::expected
- The ways: exceptions (RAII unwind), error codes, std::expected (C++23), Outcome/tl::expected libraries, asserts/aborts for bugs.
- Decision rule: know your build (exceptions may be off, CPP-13); expected/errors for recoverable, common failures; exceptions for rare failures when enabled; abort for invariant violations.
- Guidance: [C++ Error Handling: Exceptions vs std::expected vs Outcome](https://slicker.me/cpp/error_handling.htm), [std::expected in C++23, SoftwareCraft](https://softwarecraft.ch/cpp-std-expected/), [Stack Overflow: when to use std::expected instead of exceptions](https://stackoverflow.com/questions/76460649/when-to-use-stdexpected-instead-of-exceptions)
- Corpus grounding: CPP-17 (P2544R0: happy path flat to 128 threads; sad path 33x at 1% failure/128 threads, 207x at 10%), CPP-18 (2024 lock-free unwind lookup: 1,030/6,425 ms down to 34/65 ms at 128 threads), CPP-19 (CedarDB: exceptions 7.7 ms vs expected 37 ms happy path; 24,570 error checks vs 140 catch blocks), CPP-13 (exceptions/RTTI off in games), C-05 (bug classes)

### DP-CPP-2: Ownership: raw pointers vs unique_ptr vs shared_ptr/weak_ptr vs references
- The ways: raw owning pointers (legacy/dangerous), unique_ptr (sole owner), shared_ptr + weak_ptr (shared ownership), references/views (non-owning).
- Decision rule: default to unique_ptr; shared_ptr only for genuinely shared lifetimes (and break cycles with weak_ptr); raw pointers only as non-owning views; document ownership at every boundary.
- Guidance: [C++ Core Guidelines (R rules for pointers)](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), [C++ Core Guidelines: Rules for Smart Pointers, modernescpp](https://www.modernescpp.com/index.php/c-core-guidelines-rules-to-smart-pointers/)
- Corpus grounding: CPP-21 (measured: atomic refcount traffic per copy 3,616us vs 2us over 1M calls, make_shared halves allocations 200,003 to 100,003, cycle leak fixed by weak_ptr, make_shared+weak_ptr fused-memory caveat), C-09 (MiraclePtr: mechanical ownership enforcement), C-05 (the bug classes this prevents)

## Rust volume

### DP-RS-1: Choosing a string type: String vs &str vs Box<str> vs Cow
- The ways: `&str` (borrowed slice), `String` (owned, growable), `Box<str>` (owned, fixed), `Cow<str>` (clone-on-write), `Arc<str>` (shared).
- Decision rule: parameters take `&str`; owned results are `String`; fixed-size owned text can be `Box<str>` to save the capacity field; shared immutable text `Arc<str>`; avoid copies with `Cow` when usually borrowed.
- Guidance: [String vs &str, Rust FAQ](https://www.rustfaq.org/en/what-is-the-difference-between-string-and-str/), [Understanding when to use String vs str, Rust forum](https://users.rust-lang.org/t/understanding-when-to-use-string-vs-str/103746)
- Corpus grounding: RS-02 (Cloudflare: 100 TB saved by per-entry choices), RS-20 (Sentry SDK: the whole string-type field measured on size/clone/SSO, wrapped in a newtype)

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
- Corpus grounding: JV-12 (JEP 280: + is runtime-optimized indy concat, measured), JV-13 (JDK 16 JMH: reused builder 5.2x/11x, quadratic trap), JV-03 (allocation doctrine)

## JavaScript volume

### DP-JS-1: Asynchrony: callbacks vs promises vs async/await
- The ways: callbacks (error-first), promises (composable, then/catch), async/await (sync-looking), event emitters, streams.
- Decision rule: async/await for top-down logic; promises for concurrency combinators (all/race/allSettled); raw callbacks only at the lowest level or for event subscriptions.
- Guidance: [Using promises, MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises), [How to use promises, MDN Learn](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Promises)
- Corpus grounding: JS-15 (V8: await was 3 microticks, now 1, Promise.all 8x, await beats hand-written chains), JS-16 (unbounded Promise.all crashed a migration; 10K ops: 2 min/1.2 GB vs 8 min/200 MB vs 6 min/50 MB), JS-17 (async_hooks empty hook: +69% doxbee, ~2x wikipedia, hapi -33% req/s), JS-01 (optimizer), JS-02 (JS thread budget)

## HTML/CSS volume

### DP-WEB-1: Page layout: flexbox vs grid vs floats/positioning
- The ways: flexbox (one-dimensional), grid (two-dimensional), floats (legacy flow), absolute positioning, multi-column.
- Decision rule: content-driven rows/lines → flexbox; deliberate two-dimensional layouts → grid; they compose (grid for the page, flex for components).
- Guidance: [Relationship of grid layout to other layout methods, MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Relationship_with_other_layout_methods), [Relationship of flexbox to other layout methods, MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout/Relationship_with_other_layout_methods)
- Corpus grounding: WEB-31 (grid vs flexbox paint timings measured: engines disagree, deltas small), WEB-03 (reserved geometry prevents CLS), WEB-16 (CLS fixes, +15% page views/session)

### DP-WEB-2: Sizing units: px vs em vs rem vs vh/vw vs ch
- The ways: px (absolute), em (relative to element), rem (relative to root), vh/vw (viewport), ch (character width), %.
- Decision rule: rem for type scale and spacing (user-zoom friendly), px only for hairlines/shadows, viewport units for full-screen composition, em for component-relative padding.
- Guidance: [CSS Units: when to use rem, em, px, freecodecamp](https://www.freecodecamp.org/news/css-units-when-to-use-each-one/), [CSS Units Guide, Saeloun](https://blog.saeloun.com/2024/07/22/css-units/)
- Corpus grounding: WEB-33 (measured: 3.08% of Internet Archive users at a non-default root font size, the population px sizing excludes), WEB-18 (font metrics and fallbacks), WEB-03 (stable geometry); rationale: Comeau rem-vs-px decision model (should the value track the user type scale?)

### DP-WEB-3: Markup semantics: div vs section vs article vs nav
- The ways: generic div/span vs landmark/sectioning elements (header, nav, main, article, section, aside, footer) vs lists/tables used correctly.
- Decision rule: every container should answer "what is this?"; if the answer is "a box," use div; landmarks give accessibility and SEO for free.
- Guidance: [<article>, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/article), [<section>, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section), [Structuring documents, MDN Learn](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents)
- Corpus grounding: WEB-30 (67.7% of screen reader users navigate by headings first; landmarks secondary), WEB-16 (news-article structure and engagement)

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
- Corpus grounding: PY-05 (gradual typing program at Dropbox); PY-15 (Pydantic: runtime structural validation at boundaries); Rationale, not measured: [PEP 544: Protocols, first-party design](https://peps.python.org/pep-0544/)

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
- Corpus grounding: DP-RS-1's Rust mirror; RS-02 (per-object overhead); CPP-16 (the dangling-view bug class and the static analysis that catches it)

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
- Corpus grounding: RS-12 (Tokio scheduler: hand-tuned where it matters), RS-19 (fusion measured at the assembly level: three spellings, one binary; plus the composition footgun)

## Java volume (continued)

### DP-JV-3: Absence: null vs Optional vs sentinel vs exceptions
- The ways: return null (NPE minefield), Optional<T> return types, sentinels (-1, empty string), throw, default values.
- Decision rule: Optional for return types of getters that may find nothing (never for fields/params); throw for impossible states; avoid null as a value in new APIs.
- Guidance: [Guide To Java Optional, Baeldung](https://www.baeldung.com/java-optional), [Optional vs null, Stack Overflow](https://stackoverflow.com/questions/28746482/optional-vs-null-what-is-the-purpose-of-optional-in-java-8)
- Corpus grounding: JV-03 (allocation discipline); Rationale, not measured: [Optional, JDK API docs](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Optional.html) and Brian Goetz's statement of intent as spec lead ([Stack Overflow](https://stackoverflow.com/questions/26327957/should-java-8-getters-return-optional-type/26328155#26328155))

### DP-JV-4: Data carriers: class vs record vs Lombok
- The ways: hand-written final class, record (concise, transparent, shallowly immutable), Lombok (annotation-generated), builder patterns.
- Decision rule: records for transparent data aggregates; Lombok when you need mutability/inheritance conveniences and accept annotation processing; hand-rolled when the invariant logic is the point.
- Guidance: [Java Record vs Lombok, Baeldung](https://www.baeldung.com/java-record-vs-lombok), [Lombok vs Java Records: when to use which, DEV](https://dev.to/shubham_bhati/lombok-vs-java-records-when-to-use-which-in-2026-18c3)
- Corpus grounding: JV-03 (allocation discipline), JV-11 (Netflix adopted records as data-oriented programming with pattern matching, at scale)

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
- Corpus grounding: JS-06 (bundle size: static imports enable tree-shaking), JS-13 (Cloudflare module workers: globals to explicit bindings), JS-14 (chalk 5: pure ESM, install size less than half)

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
- Corpus grounding: WEB-29 (container queries in an existing design system: opt-in convention after bake-in broke flexbox layouts), WEB-03 (stable geometry at every width)

### DP-WEB-6: Responsive images: srcset/sizes vs picture vs lazy loading
- The ways: srcset + sizes (resolution switching), picture (art direction/format switching, WEB-20), loading=lazy (WEB-04), fetchpriority, width/height (CLS).
- Decision rule: same image, many resolutions → srcset; different crops/formats → picture; below-fold → lazy; hero → fetchpriority high and never lazy.
- Guidance: [Using responsive images in HTML, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images), [<picture>, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture)
- Corpus grounding: WEB-04, WEB-10, WEB-20, WEB-24, WEB-28

### DP-PY-7: Handling errors: try/except (EAFP) vs checking first (LBYL) vs custom hierarchies
- The ways: try/except (EAFP, Pythonic), if-checks before acting (LBYL), catching broad Exception vs specific types, custom exception hierarchies, exceptions as control flow, logging and re-raising.
- Decision rule: EAFP for normal code (it avoids races and is idiomatic); catch the narrowest type that can be handled; define a small custom hierarchy per package so callers can catch one base class; never swallow exceptions silently.
- Guidance: [Errors and Exceptions, official Python tutorial](https://docs.python.org/3/tutorial/errors.html), [Python's raise: Effectively Raising Exceptions, Real Python](https://realpython.com/python-raise-exception/)
- Corpus grounding: PY-17 (EAFP vs LBYL measured crossover: 88.4 vs 99.6 ns success, 313 vs 87.1 ns all-failure, convergence near 1% error rate), PY-18 (silent release failure: failure indistinguishable from success, hour-long daily busy; fixed with bool + WARN), PY-05 (type-checked 4M lines: error contracts become visible), DP-PY-2 (lazy logging args pair with error logging)

### DP-PY-8: Resource cleanup: with vs try/finally vs contextlib vs async with
- The ways: try/finally (manual), with statement + __enter__/__exit__, contextlib decorators/generators (contextmanager, closing, ExitStack), async with for async resources, atexit (last resort).
- Decision rule: always scope-bound cleanup via with; compose many managers with ExitStack; use contextmanager for one-off helpers; async resources need async with (asyncio case PY-09).
- Guidance: [contextlib module docs, official](https://docs.python.org/3/library/contextlib.html), [Python Context Managers: Master with, async with and Resource Safety, DEV](https://dev.to/kaushikcoderpy/python-context-managers-master-with-async-with-resource-safety-2026-114o)
- Corpus grounding: PY-22 (return-in-finally discards the in-flight exception, primary demo), PY-09 (async rewrite), PY-06 (fork/CoW: cleanup and state discipline), PY-18 (silent release inside finally, cross-link)

### DP-PY-9: Logging: print vs logging vs structured logs
- The ways: print (throwaway/debug), logging module (levels, handlers, formatters), lazy %-formatting, structured logging (JSON), third-party (loguru, structlog).
- Decision rule: anything that must survive past development goes through logging; use lazy %-args so disabled levels cost nothing (DP-PY-2); structured logs when machines read them.
- Guidance: [logging best practices, Real Python reference](https://realpython.com/ref/best-practices/logging/), [Python Logging Best Practices, SigNoz](https://signoz.io/guides/python-logging-best-practices/), [Why use logging instead of print, Stack Overflow](https://stackoverflow.com/questions/6918493/in-python-why-use-logging-instead-of-print)
- Corpus grounding: PY-16 (filter placement beats library choice: ~5% vs ~60% on a 1M-URL/day pipeline), PY-08 (efficiency program: measurement culture starts with logs), PY-10 (py-spy complements logs)

### DP-PY-10: Collections: list vs deque vs heapq vs dict/set vs array
- The ways: list (all-purpose, O(n) inserts at front), collections.deque (O(1) ends), heapq (priority), dict/set (membership), array/bytes (compact numerics), numpy (vectorized).
- Decision rule: membership and lookups → dict/set; queues and sliding windows → deque; priority scheduling → heapq; bulk numeric data → array/numpy; list otherwise.
- Guidance: [Common Python Data Structures, Real Python](https://realpython.com/python-data-structures/), [Stop Using Lists for Everything, Medium](https://medium.com/the-pythonworld/stop-using-lists-for-everything-these-data-structures-are-better-4387240e2e2f)
- Corpus grounding: PY-21 (list.pop(0) drain 2,500x slower than deque.popleft() at 1M items; insert(0) and out=out+[x] also measured), PY-04 (per-instance memory), PY-02 (algorithm/data choice before runtime change)

### DP-PY-11: Testing: unittest vs pytest styles vs property-based
- The ways: unittest (xUnit, stdlib), pytest (plain asserts, fixtures, parametrize), property-based testing (Hypothesis), doctests, mock vs real objects.
- Decision rule: pytest for new code (less ceremony, better failure output); fixtures for setup seams; property-based for parsers and pure functions; keep the suite fast enough to run constantly.
- Guidance: [Pytest vs unittest vs hypothesis: Python testing frameworks in 2026, DEV](https://dev.to/ayinedjimi-consultants/pytest-vs-unittest-vs-hypothesis-python-testing-frameworks-in-2026-bc2), [Hypothesis and Pytest for Property-Based Testing, Pytest with Eric](https://pytest-with-eric.com/pytest-advanced/hypothesis-testing-python/)
- Corpus grounding: PY-23 (property-based testing at scale: 984 reports, 56-86% valid, numpy.random.wald fix), PY-18 (green 3848-test suite with an untested release path; test-first-on-the-bug protocol), PY-05 (Dropbox reliability program), C-03/C-06 (the same test-depth lesson in C: fuzzing and MC/DC)

### DP-PY-12: Typing: none vs hints vs mypy strictness ladder
- The ways: no annotations, partial hints on boundaries, full annotations with mypy, mypy --strict, pyright, runtime-enforced types (pydantic).
- Decision rule: annotate public boundaries first; raise strictness gradually (the Dropbox program did exactly this); treat types as the cheap first reliability tool before tests.
- Guidance: [mypy documentation](https://mypy.readthedocs.io/), [Type Hints in Production Python: Generics, Protocols, mypy --strict, DjangoZen](https://www.djangozen.com/tutorials/type-hints-in-production-python-generics-protocols-mypy-strict-and-pydantic-v2/)
- Corpus grounding: PY-05 (4M lines typed), PY-13 (checker speed: 1.8M lines/s), PY-14 (community measurement: 88% adoption, mypy 67%, Pydantic 62%), DP-PY-6 (Protocol vs ABC)

## C volume (continued)

### DP-C-4: const discipline: where const goes and what it buys
- The ways: const on locals, const parameters, const T* vs T* const vs const T* const, const on struct members, #define vs enum vs const, const in APIs.
- Decision rule: mark what should not change, starting at API boundaries; const on pointer targets documents and enforces read-only access; it is documentation first and (only sometimes) an optimization hint.
- Guidance: [const in C: where to put it and what it actually protects](https://onlinecompilerc.com/const-correctness-c-pointers/), [Does const-correctness boost compiler optimizations, codegenes](https://www.codegenes.net/blog/does-const-correctness-give-the-compiler-more-room-for-optimization/), [Const Correctness, C++ FAQ](https://isocpp.org/wiki/faq/const-correctness)
- Corpus grounding: C-02 (curl's safety practices), C-01 (CVE classes start as wrong assumptions about who may write what)

### DP-C-5: Undefined behavior: teach the catalog, then distrust it
- The ways: relying on UB-free code by discipline, compiler flags that turn UB classes into traps (UBSan, -ftrapv), static analysis, CERT rules, testing with sanitizers in CI.
- Decision rule: know the big UB families (overflow, out-of-bounds, aliasing, unsequenced evaluation, use-after-free); build with sanitizers in tests; never "fix" UB by reasoning about what the compiler happens to do today.
- Guidance: [Undefined Behaviour in C: what the standard actually says, flash-gordon.me.uk](https://flash-gordon.me.uk/undefined-behavior-in-c/), [Undefined behavior, cppreference](http://en.cppreference.com/w/c/language/behavior.html), [Undefined Behaviour in C and C++: Security Guide](https://nhimg.org/undefined-behaviour-in-c-and-cpp-guide)
- Corpus grounding: C-01/C-05 (UB is the CVE engine), C-10 (AddressSanitizer), C-06 (OSS-Fuzz)

### DP-C-6: Copying strings: strcpy vs strncpy vs strlcpy vs strscpy
- The ways: strcpy (no bounds), strncpy (pads, may not terminate), strlcpy (BSD, truncates safely, no error detail), strscpy (Linux kernel: bounds + error code + never unbounded reads), snprintf as a portable fallback.
- Decision rule: never strcpy into untrusted-size buffers; prefer a bounded copy that returns what happened (strscpy-style); beware strncpy's silent non-termination; the Linux kernel retired strlcpy for exactly these reasons.
- Guidance: [Ushering out strlcpy, LWN](https://lwn.net/Articles/905777/), [The many ways to copy a string in C, Martyn Afford](https://mafford.com/text/the-many-ways-to-copy-a-string-in-c/), [strcpy, strncpy, strlcpy and strscpy, Dan Carpenter](https://staticthinking.wordpress.com/2023/10/30/strcpy-strncpy-strlcpy-and-strscpy/), [strXcpy comparison, pmhahn](https://pmhahn.github.io/strXfunc/)
- Corpus grounding: C-07 (kernel retires strlcpy for strscpy), C-04 (Heartbleed: the cost of a missed bounds relationship)

## C++ volume (continued)

### DP-CPP-5: Polymorphism: virtual functions vs templates vs std::variant
- The ways: inheritance + virtual dispatch (runtime choice, cache-hostile vtables), templates/CRTP (compile-time, code bloat risk), std::variant + std::visit (closed set, branchy), function refs/std::function.
- Decision rule: runtime-open sets → virtuals; type known at compile time and perf-critical → templates; small closed sets of alternatives → variant; games often hand-roll the fastest of these (CPP-13 did dispatch without RTTI).
- Guidance: [Compile-time vs run-time polymorphism in C++, Stack Overflow](https://stackoverflow.com/questions/16875989/compile-time-vs-run-time-polymorphism-in-c-advantages-disadvantages), [Compile-time vs Run-time Polymorphism with Examples, cppmonk](https://cppmonk.com/compile-time-vs-run-time-polymorphism-in-cpp/)
- Corpus grounding: CPP-06 (data-oriented design: layout beats dispatch), CPP-13 (custom dynamic_cast), CPP-01 (let the compiler specialize)

### DP-CPP-6: Returning objects: RVO/NRVO vs move vs pointers
- The ways: returning by value (compulsory copy elision / NRVO), std::move in returns (often pessimizes), out-parameters, heap + unique_ptr return, optional/expected returns.
- Decision rule: return by value by default; the elision rules make it free in the common case; do not std::move local returns; out-params only when elision cannot apply.
- Guidance: [C++11 return value optimization or move, Stack Overflow](https://stackoverflow.com/questions/17473753/c11-return-value-optimization-or-move), [Return Value Optimization, cppcheatsheet](https://cppcheatsheet.com/notes/cpp/cpp_rvo.html)
- Corpus grounding: CPP-01/DG-04 (compiler-level wins), DP-CPP-3 (containers: vector-of-value is the fast default)

### DP-CPP-7: Resource management: manual pairs vs RAII vs smart pointers
- The ways: new/delete or fopen/fclose in mirrored pairs, try/catch cleanup, RAII guard classes, unique_ptr/shared_ptr (DP-CPP-2), scope guards.
- Decision rule: every resource gets an owner object whose destructor releases it (RAII); manual pairs only inside such owners; this single rule is what makes exceptions safe.
- Guidance: [Resource acquisition is initialization, Wikipedia](https://en.wikipedia.org/wiki/Resource_acquisition_is_initialization), [RAII, GeeksforGeeks](https://www.geeksforgeeks.org/cpp/resource-acquisition-is-initialization/)
- Corpus grounding: C-09 (MiraclePtr: mechanical cleanup of what RAII discipline prevents), C-05 (memory bug classes), DP-C-1 (the C answer to the same problem)

## JavaScript volume (continued)

### DP-JS-4: Equality: == vs === vs Object.is
- The ways: loose equality (coerces), strict equality (no coercion), Object.is (NaN/-0 aware), sameValueZero (includes).
- Decision rule: default ===; know == only for null/undefined idiom (x == null); Object.is when NaN or -0 semantics matter; a linter rule pins the team choice.
- Guidance: [Equality comparisons and sameness, MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness), [Strict equality (===), MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality)
- Corpus grounding: JS-04/JS-05 (TypeScript catches coercion-class bugs at scale)

### DP-JS-5: this binding: regular functions vs arrows vs bind/call/apply
- The ways: regular functions (this by call site), arrow functions (lexical this), bind/call/apply (explicit), class fields (auto-bound), methods vs standalone.
- Decision rule: arrows for callbacks that should inherit this; regular functions/methods for object APIs; avoid bind-based patches where a class field or arrow is clearer.
- Guidance: [Arrow function expressions, MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions), [Regular Functions vs Arrow Functions, DEV](https://dev.to/miasalazar/regular-functions-vs-arrow-functions-in-javascript-528n)
- Corpus grounding: JS-01 (V8 keeps code optimized when shapes stay monomorphic; consistent function style helps)

### DP-JS-6: DOM updates: innerHTML vs createElement vs template vs framework reconciliation
- The ways: innerHTML strings (fast to write, XSS-prone, nukes listeners), createElement/appendChild (safe, verbose), <template> + clone, DocumentFragment batching, framework VDOM/signals reconciliation.
- Decision rule: never innerHTML untrusted input; big static chunks → template/fragment; dynamic fine-grained updates → targeted node updates or a signals model (JS-09); measure: the naive benchmark answer is often wrong.
- Guidance: [innerHTML vs createElement for complex structures, Stack Overflow](https://stackoverflow.com/questions/737307/javascript-is-it-better-to-use-innerhtml-or-lots-of-createelement-calls-to-ad), [HTML strings vs the DOM API: from a small benchmark to a surprising result, DEV](https://dev.to/dariomannu/html-strings-vs-the-dom-api-from-a-small-benchmark-to-a-surprising-result-5fo6)
- Corpus grounding: JS-03 (virtualization), JS-09 (signals vs VDOM), JS-02 (bridge traffic in React Native)

## HTML/CSS volume (continued)

### DP-WEB-7: Color: hex/rgb vs hsl vs oklch
- The ways: hex/rgb (device sRGB values), hsl (human-ish but not perceptually uniform), oklch (perceptual, wide-gamut ready), color-mix, named colors.
- Decision rule: define palettes in oklch (even lightness = predictable tints/shades, P3-ready); keep hex only as an interchange format; hsl gradients have visible lightness banding.
- Guidance: [OKLCH in CSS: why we moved from RGB and HSL, Evil Martians](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl), [CSS Color Formats: HEX, RGB, HSL, oklch, DEV](https://dev.to/snappy_tools/css-color-formats-a-practical-guide-to-hex-rgb-hsl-and-oklch-2fjg)
- Corpus grounding: pairs with DP-WEB-2 (units) and DP-WEB-8 (layers): the presentation-choices cluster; WEB-26 (Almanac usage data)

### DP-WEB-8: Cascade management: specificity fights vs @layer vs naming conventions
- The ways: !important wars, specificity scoring tricks, naming conventions (BEM), @layer cascade layers, CSS modules/scoping per component, utility-first systems.
- Decision rule: declare intent with @layer (reset < base < components < overrides) instead of out-typing selectors; BEM or scoped styles inside layers; reserve !important for genuinely last-word utilities.
- Guidance: [Cascade Layers Guide, CSS-Tricks](https://css-tricks.com/css-cascade-layers/), [Cascade layers, MDN Learn](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Cascade_layers), [Specificity, MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Specificity)
- Corpus grounding: WEB-19/WEB-27 (framework pipelines that manage style delivery), WEB-03 (CLS discipline is easier with component-scoped styles)

### DP-WEB-9: Positioning: static/relative vs absolute vs fixed vs sticky
- The ways: normal flow (static), relative offset, absolute (out of flow, anchored to positioned ancestor), fixed (viewport-anchored), sticky (scroll-captured), transform-based compositing.
- Decision rule: layout in flow; absolute only inside reserved containers; fixed for chrome-level UI (mind keyboard/viewport bugs on mobile); sticky for headers/section nav; anything that moves a box must not shift the page's geometry (WEB-03's CLS rule).
- Guidance: [position, MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position), [CSS Positioning: absolute, relative, fixed, sticky, DEV](https://dev.to/ridoy_hasan/css-positioning-absolute-relative-fixed-and-sticky-5hfp)
- Corpus grounding: WEB-03 (Telegraph CLS from ads/embeds), WEB-16 (Yahoo! JAPAN CLS fixes)

## Java volume (continued)

### DP-JV-6: Collections: ArrayList vs LinkedList vs HashMap vs TreeMap
- The ways: ArrayList (contiguous, amortized append, O(1) index), LinkedList (O(1) splice, terrible locality), HashMap (O(1) expected), TreeMap (ordered, O(log n)), ArrayDeque, primitive-specialized streams/lists.
- Decision rule: ArrayList default; HashMap for keyed lookup; TreeMap only when sorted iteration is required; LinkedList almost never (locality beats splice); box-free primitives where hot.
- Guidance: [ArrayList vs LinkedList vs HashMap, Baeldung](https://www.baeldung.com/java-arraylist-vs-linkedlist-vs-hashmap), [Java Collections Framework: choosing the right structure](https://ankurm.com/java-collections-framework-choosing-right-data-structure/)
- Corpus grounding: JV-03 (allocation rate doctrine), JV-06 (LMAX: contiguous ring buffer beats pointer-chasing structures)

### DP-JV-7: Exceptions: checked vs unchecked vs error signaling
- The ways: checked exceptions (compiler-enforced), unchecked (RuntimeException family), Errors (do not catch), Result-style libraries, sealed hierarchies + pattern matching (newer style).
- Decision rule: unchecked for programming errors and modern API boundaries; checked only when recovery is a documented part of the caller's job (file formats, protocols); never swallow; keep exception creation cheap on hot paths.
- Guidance: [Checked and Unchecked Exceptions, Baeldung](https://www.baeldung.com/java-checked-unchecked-exceptions), [When to choose checked and unchecked exceptions, Stack Overflow](https://stackoverflow.com/questions/27578/when-to-choose-checked-and-unchecked-exceptions)
- Corpus grounding: JV-03/JV-04 (profiling finds where hidden costs live), JV-02 (virtual threads: blocking operations interplay with exception flow)

## Rust volume (continued)

### DP-RS-6: Smart pointers: Box vs Rc vs Arc
- The ways: Box (single owner, heap), Rc (shared, single-threaded), Arc (shared, atomic, thread-safe), Weak (break cycles), plain references when borrowing suffices.
- Decision rule: borrow first; Box for recursive/large single-owner data; Rc inside one thread; Arc only across threads (atomics are not free, RS-02 counted them); Weak to break reference cycles.
- Guidance: [When to Use Box vs Rc vs Arc in Rust, Rust FAQ](https://www.rustfaq.org/en/when-to-use-box-vs-rc-vs-arc-in-rust/), [Comparing Rust's Smart Pointers, DEV](https://dev.to/trish_07/comparing-rusts-smart-pointers-box-rc-and-arc-25c0)
- Corpus grounding: RS-02 (Cloudflare's 100 TB: every per-entry indirection and atomic counted), RS-01 (ownership made the Go→Rust rewrite drop GC spikes)

### DP-RS-7: Project structure: single crate vs cargo workspaces vs feature flags
- The ways: one crate, multi-crate workspace, workspace + [patch], feature flags for optional deps, dev-dependencies and integration tests/ layout.
- Decision rule: split a workspace when compile times or ownership boundaries demand it; features for optional integrations, not for variants that should be separate crates; keep the public API crate thin.
- Guidance: [Cargo Workspaces, The Rust Book](https://doc.rust-lang.org/book/ch14-03-cargo-workspaces.html), [Workspaces, The Cargo Book](https://doc.rust-lang.org/cargo/reference/workspaces.html), [Features, The Cargo Book](https://doc.rust-lang.org/cargo/reference/features.html)
- Corpus grounding: RS-18 (workspace and feature-flag compile-time engineering, measured), RS-13 (InfluxDB 3 rebuild), RS-04 (Pingora)

### DP-RS-8: Testing: unit in-crate vs tests/ vs doc tests
- The ways: #[test] functions inside source modules (unit), tests/ directory (integration, only public API), doc tests (examples that must compile), cargo test + criterion benches, property testing (proptest/quickcheck).
- Decision rule: unit tests next to the code for internals; tests/ for the public contract; doc tests keep examples honest; benches only for measured hot paths (RS-12's redesign was bench-driven).
- Guidance: [Testing, The Rust Book](https://doc.rust-lang.org/book/ch11-00-testing.html)
- Corpus grounding: RS-03 (Stylo parallel correctness), RS-12 (Tokio's bench-driven redesign), C-03 (the same test-depth doctrine in C)

### DP-PY-13: Sequences: eager lists vs generators vs itertools
- The ways: building a full list, generator expressions/yield (lazy, single-pass), itertools pipelines, map/filter views, bytes streaming.
- Decision rule: lazy generators for pipelines over large or unbounded data (constant memory); lists when you need length, indexing, or multiple passes; the choice is a memory model decision, not a style one.
- Guidance: [Generators in Python Explained, codeling.dev](https://codeling.dev/blog/generators-in-python/), [Generators Deep Dive: Lazy Evaluation and Memory, DEV](https://dev.to/prashant_chouksey_28055f0/python-generators-deep-dive-part-1-lazy-evaluation-memory-optimization-4bk)
- Corpus grounding: PY-19 (listcomp vs genexp measured: 87,624 vs 88 bytes; 2.75-2.91 vs 4.15-4.16 s), PY-20 (memory_profiler proof: generator 0.0 MiB vs listcomp 0.39-0.42 MiB, GC interference), PY-04 (per-instance memory), PY-08 (Instagram's efficiency program was won on memory frugality)

## C++ volume (continued)

### DP-CPP-8: Absence and alternatives: pointers vs optional vs variant vs unions
- The ways: null pointers (ambiguous: absent or bug?), std::optional (absent-or-value), std::variant (closed alternatives, visit-enforced), tagged unions (C-style, unchecked), std::any (last resort).
- Decision rule: optional for "might not be there", variant for "exactly one of these N", never raw unions in new code (type confusion is the bug class), pointers only for optional observation, not ownership.
- Guidance: [Modern C++ Alternatives to Null Pointers and Unions, Medium](https://medium.com/@athicharttangpong/modern-c-alternatives-to-null-pointers-and-unions-std-optional-and-std-variant-dccb856d4080), [optional, variant, any and expected, DataInterview](https://www.datainterview.com/courses/cpp/optional-variant), [Deep Dive into Unions in C and C++, gist](https://gist.github.com/MangaD/9f6a45317f71ac6504e11992dd8a2e4d)
- Corpus grounding: C-05 (type confusion and memory bugs dominate CVEs), DP-CPP-1 (expected ties absence to error handling)

### DP-CPP-9: Compile-time work: constexpr vs templates vs macros
- The ways: #define macros (preprocessor, no scope/type), templates (type computation), constexpr/consteval functions (ordinary-looking code at compile time), inline variables.
- Decision rule: constexpr first for compile-time values and pure computation (debuggable, typed); templates for type-level variation; macros only for include guards and conditional compilation.
- Guidance: [C++ Core Guidelines: Programming at Compile Time with constexpr, modernescpp](https://www.modernescpp.com/index.php/c-core-guidelines-programming-at-compile-time-with-constexpr/), [constexpr and template compile time, Stack Overflow](https://stackoverflow.com/questions/70383465/constexpr-and-template-compile-time)
- Corpus grounding: CPP-01 (compiler does the work), CPP-06 (data-oriented design: precomputed layout tables)

## JavaScript volume (continued)

### DP-JS-7: Event handling: direct listeners vs delegation
- The ways: one listener per element, delegation (single listener on an ancestor + target inspection), passive listeners, once/capture options, AbortController removal.
- Decision rule: delegation for many similar children (rows, list items, dynamic content); direct listeners for few, specific targets; passive: true for scroll handlers; always have a removal story.
- Guidance: [Event Listeners: Delegation VS Direct Binding, Jason Format](https://jasonformat.com/event-delegation-vs-direct-binding/), [Event Delegation in JavaScript Explained, TheCodeForge](https://thecodeforge.io/javascript/event-delegation-javascript/)
- Corpus grounding: JS-03 (virtualization: with recycled rows, delegation survives re-rendering), WEB-12/13 (INP: handler cost is interaction latency)

## HTML/CSS volume (continued)

### DP-WEB-10: Forms: native constraint validation vs JS vs server-side
- The ways: HTML input types + required/pattern/min/max (native, free a11y), Constraint Validation API (custom messages, checkValidity), JS library validation, server-side validation (the only real boundary).
- Decision rule: native first (types give keyboards, autofill, and validation for free); JS for UX polish on top, never instead; server-side always, because the network is adversarial.
- Guidance: [Using HTML form validation and the Constraint Validation API, MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation), [Client-side form validation, MDN Learn](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- Corpus grounding: WEB-12/WEB-13 (INP wins: forms are where interaction latency bites users hardest)

## Java volume (continued)

### DP-JV-8: Modeling closed sets: sealed interfaces + pattern matching
- The ways: open hierarchies with instanceof chains, sealed interface + exhaustive switch pattern matching (Java 17/21), visitor pattern, enums for fixed constants.
- Decision rule: sealed types when the set of alternatives is closed and the compiler should enforce exhaustiveness; enums for pure constants; open interfaces for plugin-style extension.
- Guidance: [Java sealed classes and exhaustive pattern matching, Neil Madden](https://neilmadden.blog/2026/04/24/java-sealed-classes-and-exhaustive-pattern-matching/), [Sealed Interfaces and Pattern Matching, Foojay](https://foojay.io/today/sealed-interfaces-and-pattern-matching-a-quick-dive-into-javas-modern-capabilities/)
- Corpus grounding: no measured case found yet; Rationale, not measured: [JEP 409: Sealed Classes, first-party design goals](https://openjdk.org/jeps/409), [Java sealed classes and exhaustive pattern matching, Neil Madden](https://neilmadden.blog/2026/04/24/java-sealed-classes-and-exhaustive-pattern-matching/)

### DP-JV-9: Abstraction: interfaces vs abstract classes
- The ways: interface (contract, multiple implementation, default methods), abstract class (shared state and partial implementation), composition over inheritance, functional interfaces.
- Decision rule: interfaces for contracts and multiple-inheritance-of-type; abstract classes only for genuinely shared implementation state; default methods keep old interfaces extensible.
- Guidance: [Using an Interface vs Abstract Class, Baeldung](https://www.baeldung.com/java-interface-vs-abstract-class), [When to use abstract classes vs interfaces, InfoWorld](https://www.infoworld.com/article/2171958/when-to-use-abstract-classes-vs-interfaces-in-java.html)
- Corpus grounding: JV-06 (LMAX: simple, testable seams over deep hierarchies); Rationale, not measured: [Abstract Methods and Classes, the Java tutorials](https://docs.oracle.com/javase/tutorial/java/IandI/abstract.html) (first-party guidance on choosing)

### DP-JV-10: Generics: wildcards and the PECS rule
- The ways: invariance (<T>), bounded wildcards (? extends T for producers, ? super T for consumers), raw types (legacy), generic methods vs generic classes.
- Decision rule: PECS (Producer Extends, Consumer Super) for flexible APIs; raw types only for legacy interop; prefer precise generics over Object-plus-casts on hot paths (casts cost).
- Guidance: [PECS: Producer Extends, Consumer Super, HowToDoInJava](https://howtodoinjava.com/java/generics/java-generics-what-is-pecs-producer-extends-consumer-super/)
- Corpus grounding: JV-03 (typed APIs avoid boxing and casts); Rationale, not measured: [Wildcard use guidelines, the Java tutorials](https://docs.oracle.com/javase/tutorial/java/generics/wildcardGuidelines.html) (first-party statement of the producer/consumer rule)

### DP-C-7: Linking: static vs dynamic
- The ways: static linking (everything in one binary), dynamic linking (.so/.dll shared), LTO-across-boundaries, dlopen plugins, semi-static (glibc excepted).
- Decision rule: static for deployment simplicity and startup (no ABI hunting), dynamic for shared security updates and memory across many processes; either way, pin and audit what you actually linked (C-02's supply-chain discipline).
- Guidance: [Static linking vs dynamic linking, Stack Overflow](https://stackoverflow.com/questions/1993390/static-linking-vs-dynamic-linking), [Static vs Dynamic Linking: profiling and optimization insights, codegenes](https://www.codegenes.net/blog/static-linking-vs-dynamic-linking/), [Static vs Dynamic Linking, Baeldung CS](https://www.baeldung.com/cs/static-dynamic-linking-differences)
- Corpus grounding: C-02 (curl: knowing your dependency surface is a security practice), C-11 (OpenSSL 3.0 providers: swapping crypto implementations)

### DP-C-8: Testing C: frameworks and the harness decision
- The ways: hand-rolled assert mains, Unity (small, embedded-friendly), CCheck/CMock, CTest + CMake harness, fuzzing (libFuzzer/AFL via OSS-Fuzz), sanitizer builds in CI.
- Decision rule: a real framework from day one (Unity if embedded); run every test under ASan/UBSan; fuzz the parsers — C's bug classes (C-01, C-05) are exactly what fuzzing finds.
- Guidance: [Unity: simple unit testing for C, ThrowTheSwitch](https://github.com/ThrowTheSwitch/Unity), [On-target embedded testing with CMake and CTest, MCU on Eclipse](https://mcuoneclipse.com/2023/12/18/modern-on-target-embedded-system-testing-with-cmake-and-ctest/)
- Corpus grounding: C-03 (SQLite MC/DC coverage), C-06 (OSS-Fuzz), C-10 (AddressSanitizer)

### DP-C-9: Compact state: bit fields vs bitmask vs struct members
- The ways: full-width struct members, bit fields (compiler-laid-out), manual masks (flags |= BIT), packed structs with offsets, arrays of bytes.
- Decision rule: readability first (plain members) unless the structure is a protocol or the count is huge; bit fields for hardware/protocol layouts; manual masks when you need exact control; never assume layout across ABIs.
- Guidance: [When to use bit-fields in C, Stack Overflow](https://stackoverflow.com/questions/24933242/when-to-use-bit-fields-in-c), [Bit Fields in C Explained, DEV](https://dev.to/amanprasad/bit-fields-in-c-explained-how-they-work-and-why-they-matter-34i9)
- Corpus grounding: DG-08 (data layout beats object design), RS-02 (per-entry constants won by compact state)

## Rust volume (continued)

### DP-RS-9: Dispatch: dyn trait objects vs generics (impl Trait)
- The ways: generics with trait bounds (static dispatch, monomorphized), dyn Trait (vtable, dynamic dispatch), enums for closed sets, boxed closures (Box<dyn Fn>).
- Decision rule: generics by default (zero cost, but code-size cost); dyn at true plugin/heterogeneous boundaries (and inside collections of mixed types); enums when the set is closed and small.
- Guidance: [dyn Trait vs. alternatives, Learning Rust (quinedot)](https://quinedot.github.io/rust-learning/dyn-trait-vs.html), [dyn Trait and impl Trait in Rust, ncameron.org](https://www.ncameron.org/blog/dyn-trait-and-impl-trait-in-rust/)
- Corpus grounding: RS-02 (indirections counted), RS-12 (Tokio: the task abstraction blends both)

### DP-RS-10: Async control flow: timeouts, cancellation, select
- The ways: tokio::time::timeout, select! over futures, CancellationToken, drop-as-cancellation (futures are lazy), abort (blunt instrument).
- Decision rule: every external call gets a timeout; cancellation is cooperative, so long loops must poll the token; prefer dropping futures over abort; never assume a cancelled task finished its writes.
- Guidance: [Cooperative cancellation in async Rust, Rust FAQ](https://www.rustfaq.org/en/how-to-implement-cooperative-cancellation-in-async-rust/), [Timeouts in async Rust, Rust FAQ](https://www.rustfaq.org/en/how-to-handle-timeouts-in-async-rust/), [Async Rust with Tokio guide, Rustify](https://rustify.rs/articles/async-rust-tokio-guide-2026)
- Corpus grounding: RS-16 (production Tokio tuning), RS-04 (Pingora at internet scale)

## JavaScript volume (continued)

### DP-JS-8: Binary data: Buffer vs streams vs blobs
- The ways: readFile into memory (Buffer), streams (constant memory, backpressure), Blob/File in browsers, ArrayBuffer/TypedArrays, Web Streams standard.
- Decision rule: streams for anything unbounded or larger than comfortable memory; buffers for small, whole-item data; TypedArrays when doing math on bytes; backpressure is the reason streams exist.
- Guidance: [When to use streams and when buffer, gist](https://gist.github.com/kirilkirkov/7669d8c26990c9c40eb85c961933ab6a), [Node.js Streams and Buffers guide, Medium](https://medium.com/@rishiofficial1820/mastering-node-js-streams-and-buffers-a-complete-developers-guide-9cf61f9acb1a)
- Corpus grounding: JS-02 (Discord RN: memory discipline on mobile), WEB-28 (Wikimedia thumbnails: streaming transforms at scale)

### DP-PY-14: Command-line interfaces: argparse vs click vs typer
- The ways: sys.argv by hand (throwaway), argparse (stdlib, declarative), click (decorator-based, composable), typer (type-hint-driven, built on click), rich UI add-ons.
- Decision rule: argparse for zero-dependency tools; click/typer when the CLI grows subcommands and shared options; typer when the codebase already leans on type hints (validation for free).
- Guidance: [Click vs Typer vs Argparse: choosing the right Python CLI framework, DevForge](https://coding-dev-tools.github.io/devforge/blog/click-vs-typer-vs-argparse-python-cli.html), [Comparative study of argparse, click, and typer, Medium](https://medium.com/@mohd_nass/navigating-the-cli-landscape-in-python-a-comparative-study-of-argparse-click-and-typer-480ebbb7172f)
- Corpus grounding: PY-10 (py-spy attaches to live services: internal CLIs are program infrastructure), PY-08 (efficiency programs live on good measurement tooling)

### DP-PY-15: Adding behavior: decorators vs explicit wrappers vs mixins
- The ways: decorators (implicit transformation at definition), higher-order wrappers applied by hand, mixins (inheritance), composition of small objects.
- Decision rule: decorators for cross-cutting concerns (retry, timing, caching) where the caller should not know; explicit wrappers when the transformation affects control flow someone must read; prefer composition over mixins; stacked decorators need naming discipline because tracebacks go through them.
- Guidance: [Python multiple inheritance or decorators for composable behaviours, Software Engineering Stack Exchange](https://softwareengineering.stackexchange.com/questions/191592/python-multiple-inheritance-or-decorators-for-composable-behaviours), [How Python Decorators Work: closures and wrappers, Python Guruji](https://pythonguruji.com/blog/how-python-decorators-work-closures-and-wrappers)
- Corpus grounding: PY-10 (profiler hooks are decorators in disguise), DP-PY-6 (Protocol: composition without inheritance)

## C volume (continued)

### DP-C-10: Organizing code: headers vs precompiled headers vs C23 modules
- The ways: #include headers + guards, header hygiene (only what is needed), precompiled headers (build-time fix), C23 modules, unity builds.
- Decision rule: keep interfaces in headers and include only what you use; PCH for build pain, not as an excuse to include the world; modules where the toolchain supports them; a clean include graph is a security practice (you can audit what you actually build).
- Guidance: [Compare header units, modules, and precompiled headers, Microsoft Learn](https://learn.microsoft.com/en-us/cpp/build/compare-inclusion-methods?view=msvc-170), [Precompiled header, Wikipedia](https://en.wikipedia.org/wiki/Precompiled_header)
- Corpus grounding: C-02 (curl: dependency and build discipline at 180k lines), C-11 (OpenSSL providers: explicit module boundaries)

### DP-C-11: Integer arithmetic: promotions, overflow, and checked ops
- The ways: trusting int (wrong), unsigned wraparound (defined but usually a bug), wider intermediates, -fwrapv/-ftrapv, UBSan, checked builtins (__builtin_add_overflow), explicit range checks.
- Decision rule: know the promotion rules (small types become int before arithmetic); treat signed overflow as UB, not as wraparound; use checked builtins at trust boundaries; never mix signedness in comparisons.
- Guidance: [Implicit type promotion rules, Stack Overflow](https://stackoverflow.com/questions/46073295/implicit-type-promotion-rules), [Integer Promotions in C, GeeksforGeeks](https://www.geeksforgeeks.org/c/integer-promotions-in-c/), [Integer Types and Overflow Rules in C, Alexander Obregon](https://alexanderobregon.substack.com/p/integer-types-and-overflow-rules)
- Corpus grounding: C-01/C-05 (integer and bounds bugs are the CVE engine), C-04 (Heartbleed), C-10 (UBSan in CI)

## C++ volume (continued)

### DP-CPP-10: Interfaces across files: headers vs C++20 modules
- The ways: header/impl split (status quo), header-only libraries (template reality), precompiled headers, C++20 named modules, header units.
- Decision rule: modules cut build times and macro leakage where the toolchain supports them; headers remain the interop lingua franca; keep template-heavy code in a form both can consume.
- Guidance: [Overview of modules in C++, Microsoft Learn](https://learn.microsoft.com/en-us/cpp/cpp/modules-cpp?view=msvc-170), [C++20 Modules in Practice, Daniel Petrovic](https://daniel-petrovic.github.io/blog/cpp20-modules-practical-guide/)
- Corpus grounding: CPP-01 (build-level wins compound), CPP-05 (Chrome: architecture at the file boundary)

## JavaScript volume (continued)

### DP-JS-9: Copying state: spread vs JSON round-trip vs structuredClone
- The ways: spread/Object.assign (shallow), JSON.parse(JSON.stringify) (deep but lossy: dates, undefined, cycles), structuredClone (deep, cycles, built-ins), immer-style copy-on-write libraries.
- Decision rule: structuredClone for real deep copies; spread for one-level updates (immutable-update style); never JSON round-trip state (silent data loss); frameworks with immutable updates want minimal copies, not deep ones.
- Guidance: [Deep copy, MDN](https://developer.mozilla.org/en-US/docs/Glossary/Deep_copy), [structuredClone vs JSON.stringify vs Spread, DEV](https://dev.to/devtalk94/structuredclone-vs-jsonstringify-vs-spread-deep-copy-guide-4mo6)
- Corpus grounding: JS-07 (React Compiler memoizes on mutation discipline), JS-09 (signals track fine-grained reads)

### DP-JS-10: Parallelism: Web Workers vs main-thread chunking vs WASM threads
- The ways: keeping it on the main thread in requestIdleCallback/rIC chunks, Web Workers (message passing, transferable ArrayBuffers), SharedArrayBuffer + threads in WASM, worker pools.
- Decision rule: chunk UI-affecting work; move CPU-heavy, UI-independent work to Workers (transfer, do not copy, the data); WASM threads for genuinely parallel compute; the main thread is the user's latency, treat it as a budget (INP).
- Guidance: [Use web workers to run JavaScript off the main thread, web.dev](https://web.dev/articles/off-main-thread), [Web Workers: The Complete Guide, DEV](https://dev.to/parsajiravand/web-workers-in-javascript-the-complete-guide-5f17)
- Corpus grounding: JS-02 (Discord: native-level mobile perf), WEB-07 (Figma: WASM for compute), WEB-12/13 (INP budgets)

## HTML/CSS volume (continued)

### DP-WEB-11: Compositional layout: grid patterns vs flex patterns and when they merge
- The ways: grid with named areas and subgrid, auto-fit/auto-fill repetition, flexbox with wrap and gap, grid-outer + flex-inner composition, fallbacks with @supports.
- Decision rule: two-dimensional control (rows and columns together) or alignment across items → grid; content-driven one-dimensional flow → flex; compose them (grid page, flex components) instead of fighting one into the other's job.
- Guidance: [CSS Grid vs Flexbox: When to Use Each, decision guide](https://cssawwwards.com/blog/css-grid-vs-flexbox-when-to-use-2026), [CSS Grid vs Flexbox: Which Should You Use, csspixels](https://www.csspixels.com/blog/css-grid-vs-flexbox)
- Corpus grounding: WEB-29 (container queries: only components that benefit get them), DP-WEB-1 (the base grid/flex rule), WEB-03 (layout choice is a CLS decision)

## Java volume (continued)

### DP-JV-11: String building: text blocks vs concat vs format
- The ways: + concatenation, StringBuilder (DP-JV-2), String.format/MessageFormat, text blocks (Java 15+), formatted templates with placeholders.
- Decision rule: text blocks for multi-line literals (SQL, JSON, HTML) with explicit \s escapes for trailing space; format for runtime interpolation; keep both out of hot loops (allocation doctrine).
- Guidance: [Programmer's Guide to Text Blocks, Oracle](https://docs.oracle.com/en/java/javase/15/text-blocks/index.html), [Text Blocks, Java 25 language guide](https://docs.oracle.com/en/java/javase/25/language/text-blocks.html)
- Corpus grounding: JV-03 (keep it out of hot loops); Rationale, not measured: [JEP 378: Text Blocks](https://openjdk.org/jeps/378) and [The Java Version Almanac, Cay Horstmann](https://javaalmanac.io/features/textblocks/)

## Rust volume (continued)

### DP-RS-11: Module layout: mod vs pub vs pub(crate) vs pub use
- The ways: flat modules, nested module trees, pub (fully public), pub(crate)/pub(super) (internal), pub use re-exports (curated API), #[doc(hidden)].
- Decision rule: make the default private; widen visibility only when a compile error asks; pub(crate) for internal seams; the crate's public API is what pub use says it is, not what the tree contains.
- Guidance: [Visibility and privacy, Rust Reference](https://doc.rust-lang.org/reference/visibility-and-privacy.html), [Modules: controlling scope and privacy, The Rust Book](https://doc.rust-lang.org/book/ch07-02-defining-modules-to-control-scope-and-privacy.html), [How to use pub and visibility, Rust FAQ](https://www.rustfaq.org/en/how-to-use-pub-and-visibility/)
- Corpus grounding: no measured case found yet; Rationale, not measured: [Rust API Guidelines, rust-lang](https://rust-lang.github.io/api-guidelines/), [Visibility and privacy, Rust Reference](https://doc.rust-lang.org/reference/visibility-and-privacy.html)

### DP-RS-12: Custom iteration: implement Iterator vs return Vec vs callbacks
- The ways: implementing Iterator/IntoIterator for your type (lazy, composable), returning Vec (eager, simple), callback/closure APIs (visitor-style), streaming readers.
- Decision rule: implement Iterator for anything walkable (it composes with the whole adapter ecosystem and stays lazy); return Vec only for small, finite results; visitor callbacks when traversal is shared and iteration semantics are complex.
- Guidance: [Implementing Iterator and IntoIterator in Rust, DEV](https://dev.to/wrongbyte/implementing-iterator-and-intoiterator-in-rust-3nio), [IntoIterator, std docs](https://doc.rust-lang.org/std/iter/trait.IntoIterator.html), [How to implement custom iterators, Rust FAQ](https://www.rustfaq.org/en/how-to-implement-custom-iterators/)
- Corpus grounding: RS-02 (memory frugality: laziness avoids intermediate vectors), DP-RS-5 (zero-cost iteration)


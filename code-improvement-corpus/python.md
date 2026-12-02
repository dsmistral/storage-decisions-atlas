# Python cases

## PY-01: Instagram disabled the cyclic garbage collector
- Source: [Dismissing Python Garbage Collection at Instagram](https://instagram-engineering.com/dismissing-python-garbage-collection-at-instagram-4dca40b29172) (primary); follow-up talk: [There and Back Again: Disable and re-enable garbage collector at Instagram, PyCon 2018](https://speakerdeck.com/pycon2018/zekun-li-there-and-back-again-disable-and-re-enable-garbage-collector-at-instagram) (primary)
- Context: Instagram ran one of the world's largest Django deployments, Python 2.7 at the time.
- Problem: The cyclic GC's gen-0 collections touched every object, which forced copy-on-write pages to be copied after fork, and GC pauses cost CPU.
- Change: They disabled the cyclic GC in production (deliberately leaking reference cycles) and pinned/leaked one object per GC-tracked class to stop copy-on-write page copying.
- Measured result: Double-digit percentage gains; roughly 10% of infrastructure cost saved (secondary write-up: [Arpit Bhayani](https://arpitbhayani.me/videos/disabling-python-garbage-collection-instagram/)).
- Transferable rule: In forked CPython servers, reference counting and GC behavior interact with copy-on-write memory; GC tuning is an infrastructure cost lever, not just a latency lever.
- When not to apply: Later Instagram work re-enabled the GC (see the PyCon 2018 follow-up); long-running processes with many cycles will leak unboundedly without it.

## PY-02: Dropbox's Python optimization anecdote
- Source: [A Python Optimization Anecdote](https://dropbox.tech/application/a-python-optimization-anecdote) (primary)
- Context: Dropbox's client infrastructure.
- Problem: A tool was too slow in pure Python.
- Change: Profile first, then a targeted rewrite of the single hot function in optimized Python (data-structure and algorithm changes) rather than a wholesale rewrite.
- Measured result: Large speedup from a small, localized change; exact figures in the post.
- Transferable rule: Profile before optimizing; in Python the win usually lives in a handful of hot functions, not across the codebase.

## PY-03: CPython 3.11 specializing interpreter
- Source: [What's New in Python 3.11](https://github.com/python/cpython/blob/main/Doc/whatsnew/3.11.rst) (primary); background: [The Specializing Interpreter in CPython 3.11+](https://www.kherashanu.com/blogs/2020-specializing-interpreter-cpython-311) (secondary), [Microsoft for Python Developers Blog](https://devblogs.microsoft.com/python/python-311-faster-cpython-team/) (primary)
- Context: The CPython interpreter itself (a large C program) was optimized by the Faster CPython team.
- Problem: CPython's generic bytecode interpretation was slow across common operations (attribute loads, binary ops, calls).
- Change: A specializing adaptive interpreter (quickening): hot bytecodes get replaced with specialized forms that assume the common type/layout, plus inlined Python-to-Python calls, cheaper frames, and a new exception design.
- Measured result: 10-60% faster than 3.10 on the pyperformance suite, average ~25% (per the official whatsnew).
- Transferable rule: Upgrading the runtime can be the cheapest large speedup available: zero code change, and it compounds with your own optimizations.

## PY-04: `__slots__` for per-instance memory
- Source: [Python __slots__: cut instance memory by 40-60% without changing your logic](https://dev-flow.io/en/posts/python-slots-memory-optimization/) (secondary)
- Context: General technique, relevant whenever millions of small objects are alive at once.
- Problem: Every plain-class instance carries a `__dict__`, which dominates memory for small objects.
- Change: Declare `__slots__` so instances use fixed slots instead of a dict.
- Measured result: Roughly 40-60% per-instance memory reduction reported.
- Transferable rule: When object count is the memory driver, kill per-object dictionaries before reaching for C extensions.
- When not to apply: `__slots__` breaks dynamic attributes and interacts with multiple inheritance; measure your real object population first.

## PY-05: Type checking 4 million lines at Dropbox
- Source: [Our journey to type checking 4 million lines of Python](https://dropbox.tech/application/our-journey-to-type-checking-4-million-lines-of-python) (primary)
- Context: Dropbox's monolithic Python codebase.
- Problem: A large untyped Python codebase is hard to refactor safely; bugs surface at runtime.
- Change: Gradual adoption of mypy, module by module, with migration tooling and enforced conventions.
- Measured result: 4M lines type-checked; the post documents the adoption path and bug classes caught.
- Transferable rule: For improvement beyond speed, gradual typing is the proven way to make huge Python codebases safely changeable.

## PY-06: A fork, copy-on-write, and a bug
- Source: [A War Story About a Python, a Fork, a Cow, and a Bug](https://blog.codingconfessions.com/p/a-war-story-involving-a-python-a) (secondary)
- Context: A production Python service using multiprocessing with fork.
- Problem: Subtle interactions between CPython reference counting, copy-on-write pages, and long-lived data made memory usage balloon and debugging extremely hard.
- Change: Understanding the interpreter's object model and reworking the shared-data strategy.
- Measured result: See post; the value is the diagnostic method as much as the fix.
- Transferable rule: Efficiency work in Python often means understanding the interpreter's object model (refcounts, GC, freelists), because runtime internals decide your memory behavior.

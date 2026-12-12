successfully downloaded text file (SHA: d83e5a9ac2b5f6fa3aa597547bd870bd2b864c84)---
title: "Allocating memory: stack vs heap vs arena"
number: 2
objectives:
  - name the four costs inside a malloc call and predict when they matter
  - match an allocation method to a lifetime shape instead of a habit
  - price the group-lifetime trade: individual frees for one bulk reset
---

# Allocating memory: stack, heap, and arena

*Decision point:* **DP-C-2**.

## Hook

Two benchmarks of the same shape, run on different machines in different
years, agree. Allocate a million small objects, then free them all. On an
M4 Pro, `malloc` needed about 8.77 ms and `free` another 15.07 ms; an arena
allocated in 0.84 ms and reset in 42 nanoseconds, about 10x faster to
allocate and roughly 358,000x faster to release (case C-13). In a C++
frame benchmark, 1,000 allocations per frame cost 7.7 ns each through
`malloc/free` and 0.8 ns through an arena, with the standard
`pmr::monotonic_buffer_resource` in between at 2.0 ns (case CPP-20).

Ten-fold differences in the language's most basic operation deserve an
explanation. The explanation is not "arenas are magic." It is that
`malloc` is paying for something, and most allocations do not need what it
buys.

## The ways

**Automatic (stack)** - the default: allocation is a pointer subtract, and
release is the function returning:

```c
int process_packet(const uint8_t *pkt, size_t len) {
    uint8_t copy[1500];          /* lives until return, no code needed */
    if (len > sizeof copy) return -1;
    memcpy(copy, pkt, len);
    return parse(copy, len);
}
```

**malloc/free per object** - the general-purpose heap: any size, any
lifetime, individually released:

```c
Student *s = malloc(sizeof *s);
if (!s) return -1;
s->name = strdup(name);
/* ... every exit path must release both ... */
free(s->name);
free(s);
```

**Pools** - fixed-size objects, same lifetime, recycled from a free list:

```c
Pool *p = pool_create(sizeof(Job), 256);
Job *j = pool_alloc(p);      /* O(1), no search, cache-warm */
pool_free(p, j);             /* returns the slot, not the memory */
```

**Arenas (regions, bump allocators)** - one large block; allocation is a
pointer bump, and everything is released at once:

```c
Arena *a = arena_create(64 * 1024 * 1024);
for (;;) {                       /* one frame, request, or parse */
    Config *c  = arena_alloc(a, sizeof *c);
    Row   *row = arena_alloc(a, row_size);
    /* ... use them ... */
    arena_reset(a);              /* frees everything: one assignment */
}
```

**alloca** - stack allocation with a runtime size; mentioned to be
avoided: it has no failure path, and overflow corrupts the stack it lives
on.

## Why they differ

**What malloc buys, and what it costs.** A general-purpose allocator must
handle any size at any time from any thread (case CPP-20 walks the
costs): take a lock, search a free-list structure for a fitting block,
write size metadata next to the block, unlock; and `free` reverses the
work and coalesces. That generality is worth paying for when sizes and
lifetimes really are arbitrary. The measured bill in the two benchmarks:
about 7.7 ns per allocation in the best case for `malloc` (single thread,
one size class, warm per-thread cache; the authors note none of the
worse cases help `malloc`), 15 ms of `free` for a million objects.

**The stack removes the problem by scoping it.** No lock, no search, no
metadata, no leak: the lifetime is lexical. Its limits are the size cap
and the one shape it supports: memory that dies when the function
returns.

**The arena removes the problem by grouping it.** If a set of objects is
born together and dies together (a frame, a request, a parse, a level),
then the N individual release decisions collapse into one reset, and
@eq-alloc-cost is what that collapse does to the cost:

$$ T_{\text{frame}}(N) \;=\; N\,(C_{\text{malloc}} + C_{\text{free}}) \qquad\text{becomes}\qquad T_{\text{frame}}(N) \;=\; N\,C_{\text{bump}} + C_{\text{reset}} $${#eq-alloc-cost}

The measured constants: $C_{\text{bump}} \approx 0.8$ ns and
$C_{\text{reset}}$ measured in nanoseconds, against
$C_{\text{malloc}} + C_{\text{free}}$ measured in tens of nanoseconds per
object. The arena also packs objects contiguously with no per-object
header, which is cache-friendlier (the same per-entry-constant logic as
case RS-02), and it deletes an entire bug class for that data: leaks and
double-frees cannot exist where there is no individual free.

**The trade is lifetime discipline.** The arena's "limitation" is that no
object can be released early and none can outlive the reset. Leite's
framing (case C-13) is the useful one: in game engines, servers, and
compilers, most allocations already *are* group-lifetime; the general
allocator was serving a need most call sites do not have. Where lifetimes
nest (a 50-microsecond scratch inside a 16-millisecond frame), a scoped
arena carved from the parent restores granularity without returning to
`malloc`.

**The safety corollary closes a loop with this volume's first chapter.**
Chapter 01's cleanup ladder exists because every `malloc` needs a
matching `free` on every exit path ($k(k+1)/2$ release statements at the
worst nesting). For group-lifetime data, the arena deletes that ladder:
there is one reset and no per-object release to interleave with error
returns.

![Where the allocation methods put memory. Left: malloc scatters blocks across the heap, each carrying allocator metadata, with free-list work on every call. Right: an arena packs objects contiguously after one reservation; reset moves one pointer. Bottom: measured cost per allocation from the frame benchmark (case CPP-20).](assets/fig-02-arena-vs-heap.svg)

## Decision rule

Match the method to the lifetime shape, cheapest shape first:

- **Lifetime matches the scope, size is a compile-time constant or
  capped**: stack. Automatic, safe, fastest. Check the size cap.
- **Born together, die together** (frame, request, parse, level, phase):
  arena. One reset, no per-object frees, contiguous layout, and the
  cleanup ladder of chapter 01 disappears for that data. Where lifetimes
  nest, scope a child arena.
- **Many same-size objects, recycled independently**: pool. O(1)
  alloc/free without heap search, stable at steady state.
- **Long-lived, shared, genuinely arbitrary lifetime**: heap with a
  documented owner. This is what `malloc` is *for*; the owner's name
  belongs in a comment or the API.
- **Never `alloca` in production paths**: no failure path, stack
  corruption on overflow.
- If profiling shows the heap itself is the bottleneck but lifetimes are
  truly arbitrary, swapping the general allocator (CPP-08, CPP-09:
  jemalloc, mimalloc) is the measured middle path before redesigning
  lifetimes.

## From the field

- **C-13** (primary measurement, code published): 1 million small
  random-sized objects on an M4 Pro: malloc 8.77 ms plus free 15.07 ms;
  arena 0.84 ms plus a 42 ns reset. The deallocation gap (358,000x) is
  the group-lifetime trade in one number.
- **CPP-20** (primary measurement, reproduced on Compiler Explorer):
  1,000 32-byte objects per frame, GCC 14.4 at -O2: malloc/free 7.7 ns
  per object, arena 0.8 ns (9.6x), zeroed arena 0.9 ns, the standard
  `pmr::monotonic_buffer_resource` 2.0 ns (3.8x). Zeroing costs about
  0.13 ns per allocation; generality costs the rest.
- **CPP-08, CPP-09** (primary): when lifetimes really are arbitrary,
  replacing the general allocator (Facebook's jemalloc deployment,
  mimalloc's design) is the measured fix; the arena is for when they are
  not.
- **RS-02** (primary): Cloudflare's 100 TB came from per-entry constants
  times billions of entries; the arena's headerless contiguous layout is
  the same lever applied to allocation metadata.
- Cross-reference: chapter 01's cleanup ladder (@eq-cleanup-review) is
  the bookkeeping the arena deletes; the Rust volume's chapter 01 is the
  same lifetime question answered by the type system instead of
  convention.

## Checks

1. A request handler makes 200 allocations and releases them all when the
   response is sent. Rewrite the cost with @eq-alloc-cost both ways and
   say which term disappears.
2. Why is the arena's "no individual free" a *safety* feature for
   group-lifetime data but a footgun for long-lived caches? Name the bug
   class each way eliminates or invites.
3. Case CPP-20 measures `pmr::monotonic_buffer_resource` at 3.8x malloc
   but 2.5x slower than the hand-rolled arena. When is the standard type
   the right choice anyway?
4. A teammate proposes `alloca(len)` to avoid a `malloc` in a parser. Give
   the two structural reasons this chapter rejects it, and the legal
   alternatives at each lifetime rung.

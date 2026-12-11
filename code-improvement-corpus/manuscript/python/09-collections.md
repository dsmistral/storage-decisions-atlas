---
title: "Collections: list vs deque vs set/dict vs heapq vs array"
number: 9
objectives:
  - read a container's memory layout and predict which operations are slow
  - recognize the 10x-data-100x-time signature of a hidden quadratic
  - pick the container from the operation, not from habit
---

# Collections: list vs deque vs set/dict vs heapq vs array

*Decision point:* **DP-PY-10**.

## Hook

A queue of one million tasks drains in 58 seconds. The code looks innocent:

```python
tasks = get_tasks()               # a plain list, a million items
while tasks:
    task = tasks.pop(0)           # "take the next one"
    process(task)
```

Changing `tasks.pop(0)` to `tasks.popleft()` on a `deque` brought the drain
from **57.96 s to 0.023 s** (case PY-21), about 2,500x, with one line
changed. Nothing about the second version is clever. It is just a container
whose layout matches the operation.

## The ways

**list** - the all-purpose dynamic array:

```python
tasks.append(t)     # O(1): nothing moves
tasks.pop()         # O(1): remove the end
tasks.pop(0)        # O(n): everything shifts left
tasks[500]          # O(1): direct index
```

**collections.deque** - O(1) at both ends:

```python
from collections import deque
tasks = deque()
tasks.append(t)         # right end, O(1)
tasks.popleft()         # left end, O(1): the queue operation
```

**set / dict** - hash tables, membership and lookup:

```python
seen = set()
if request_id in seen:          # O(1) average, not an O(n) scan
    return
seen.add(request_id)
```

**heapq** - a priority queue on top of a list:

```python
import heapq
heap = []
heapq.heappush(heap, (deadline, job))    # O(log n)
deadline, job = heapq.heappop(heap)      # always the smallest first
```

**array / bytes** - unboxed numeric storage:

```python
from array import array
samples = array("d", mic_data)     # C doubles, not boxed PyObjects
```

## Why they differ

The costs come from memory layout. A Python list is one contiguous block of
pointers: indexing is arithmetic, but removing the front leaves a gap, so
every remaining element shifts one slot left. Do that once per element and
the total work is

$$ C_{\text{pop-front}} = \sum_{k=1}^{n} k \approx \frac{n^2}{2} \text{ element moves}, \qquad C_{\text{popleft}} = n \text{ moves}. $${#eq-queue-drain}

That is half a trillion moves for a million tasks, and it is exactly what
case PY-21 measured: 10,000 items 0.004 s vs 0.0002 s, 100,000 items 0.548 s
vs 0.0018 s, 1,000,000 items 57.96 s vs 0.023 s. The left column grows 100x
when data grows 10x; the deque column grows 10x. That ratio is the
signature of a hidden quadratic, and it is worth memorizing as a warning
sign in any profile.

`deque` gets its O(1) ends from a different layout: a list of blocks, so
`popleft` moves a boundary instead of a million pointers. Its price: no
fast middle insertion, no slicing.

**set and dict** trade order and memory for O(1) average membership. A list
membership test is a scan; at five million items the scan is the program.
The hash table costs extra memory and gives up ordering, and it only pays
when the question is "is it there?" rather than "where is it?"

**heapq** answers a different question: not membership but precedence. It
keeps the smallest element at the root, so push and pop are O(log n), and
it is the standard engine for schedulers, best-first search, and top-k.

**array and numpy** remove the per-item object overhead: an `array("d")`
stores raw C doubles instead of pointers to boxed PyObjects. It is the same
frugality instinct as `__slots__` (PY-04) applied to containers, and it
matters when the element count is the memory driver.

One cross-link worth its weight: PY-21 also measured the `str +=` trap from
chapter 03 and got the same numbers we predicted. Building a string with
`+=` on a plain local was fast (0.008 s for 300,000 iterations, CPython's
in-place realloc), but with a second reference in scope it was **0.665 s**
and on an attribute **0.658 s**, about 80x slower, because the optimization
requires exactly one reference. The chapter 03 rule stands: `join` is the
portable contract.

![A list is one contiguous block, so pop(0) shifts every remaining pointer left (quadratic drain); a deque is a list of blocks, so popleft moves a boundary (linear). The measured drain times from PY-21: 57.96 s vs 0.023 s at one million items.](assets/fig-09-list-vs-deque.svg)

## Decision rule

Choose from the operation, not from habit:

- "Is this item in the collection?" → **set / dict** (hash, O(1) average).
- FIFO/LIFO at the ends, BFS worklists → **deque** (O(1) both ends).
- "Give me the most urgent" → **heapq** (O(log n) push/pop).
- Bulk numerics, millions of elements → **array / numpy** (unboxed).
- Everything else (indexing, slicing, mixed ops, small n) → **list**.
- And in any profile: **10x more data, ~100x slower** → a quadratic is
  hiding in a container operation (PY-21).

## From the field

- **PY-21**: the 2,500x queue drain, plus `insert(0, x)` (1.377 s vs 0.002
  s for 100,000 items), plus `out = out + [x]` (1.988 s vs 0.0007 s for
  append), plus the independent confirmation of the `str +=` single-reference
  trap (0.008 s vs 0.665 s).
- **PY-02**: Dropbox's fastest wins came from profiling one hot function and
  changing its data structures. This chapter is the menu of what to change
  them to.
- **PY-04**: when millions of small objects dominate memory, fix the
  per-instance cost (`__slots__`, 40-60%); containers and instances are the
  two halves of the same frugality problem.
- **PY-08**: Instagram ran efficiency as a measurement program; container
  choices were made from profiler data, and the 10x/100x signature above is
  what to look for in it.

## Checks

1. You need the top 100 values from a stream of ten million. Which two
   containers in this chapter fit, and why is "sort everything" the wrong
   first move?
2. A profile shows 10x more requests costing ~100x more CPU in one function.
   What do you look for before reading any code?
3. Explain, using eq. @eq-queue-drain, why `pop(0)` survived review for
   years on a queue of a few hundred tasks.
4. Your `seen` set must preserve insertion order for reporting. What are
   your two options, and what does each cost?

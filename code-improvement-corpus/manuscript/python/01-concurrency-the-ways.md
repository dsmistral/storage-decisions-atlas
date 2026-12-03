---
title: "Running things concurrently: asyncio vs threading vs multiprocessing"
number: 1
objectives:
  - choose between threads, asyncio, and processes and say why
  - predict when the GIL makes threads useless and when it does not
  - recognize the fork + copy-on-write trap before it bites
---

# Running things concurrently: asyncio vs threading vs multiprocessing

*Decision point:* **DP-PY-1**.

## Hook

You have a crawler that fetches 500 pages. Fetching one page takes 200 ms and
the parsing takes 2 ms. Sequentially that is 101 seconds, almost all of it
waiting for the network.

```python
import urllib.request

def crawl(urls):
    results = []
    for url in urls:                       # one page at a time
        html = urllib.request.urlopen(url).read()
        results.append(parse(html))
    return results
```

You have four cores. Common sense says: four threads, then. Run it. It is no
faster. Four processes are faster but eat 500 MB of memory. And one loop with
`asyncio` is fifteen times faster than the original. Why?

## The ways

**Sequential** - the baseline; one thing at a time:

```python
def crawl(urls):
    return [parse(fetch(url)) for url in urls]
```

**Threads** - the OS interleaves them, the GIL interleaves them harder:

```python
from concurrent.futures import ThreadPoolExecutor

def crawl(urls):
    with ThreadPoolExecutor(max_workers=32) as pool:
        htmls = list(pool.map(fetch, urls))
    return [parse(h) for h in htmls]
```

**asyncio** - one thread, many explicit waits:

```python
import asyncio
import aiohttp

async def crawl(urls):
    async with aiohttp.ClientSession() as session:
        async def get(url):
            async with session.get(url) as resp:
                return await resp.read()
        htmls = await asyncio.gather(*[get(u) for u in urls])
    return [parse(h) for h in htmls]
```

**multiprocessing** - separate interpreters, true parallelism:

```python
from concurrent.futures import ProcessPoolExecutor

def crawl(urls):
    with ProcessPoolExecutor() as pool:
        return list(pool.map(fetch_and_parse, urls))
```

**Free-threaded Python 3.13+** - the GIL becomes optional:

```python
# run on a free-threaded build (python3.13t) and threads parallelize
# CPU work for real; the same code changes nothing
```

## Why they differ

![Three concurrency models: threads share one interpreter under the GIL, asyncio interleaves tasks on one event loop, multiprocessing runs separate interpreters in parallel.](assets/fig-01-concurrency-models.svg)

One sentence per model, down at the machine level:

- **Sequential**: nothing overlaps, but nothing fights either.
- **Threads**: the OS may run them on several cores, but CPython holds the
  Global Interpreter Lock, so only one thread executes Python bytecode at a
  time. A thread blocked in a network call releases the GIL, which is why
  threads still help IO.
- **asyncio**: a single-threaded event loop. Tasks hand control back at every
  `await`, so the loop can run thousands of sockets with no locks and almost
  no memory per task. It only helps if your work actually waits.
- **multiprocessing**: each process is a whole interpreter with its own GIL,
  so CPU work genuinely runs in parallel. The price is copying: data crosses
  process boundaries by pickle, and `fork`-ed children inherit a snapshot of
  the parent's memory that stops being shared the moment refcounts touch it.
- **Free-threaded builds**: remove the GIL so threads parallelize CPU work,
  at some single-thread speed cost. New, and the ecosystem is catching up.

The speedup ceiling for the waiting part is the part of the work that can
overlap at all. With a serial fraction $T_s$ and a parallelizable fraction
$T_p$ spread over $N$ workers, the best you can ask for is

$$ T_{\text{total}} \approx T_s + \frac{T_p}{N}. $${#eq-concurrency-ceiling}

Threads on CPython cannot even reach that ceiling for CPU work: they have
$N$ workers but effectively $N = 1$ for bytecode.

## Decision rule

- CPU-bound parallel work → **processes** (or free-threaded builds when your
  dependencies support them).
- Many concurrent connections or sockets → **asyncio**.
- Modest IO concurrency with blocking libraries → **threads**.
- Unsure? Profile first: if the hot path is waiting, any model works; if it
  is computing, only processes do.

## From the field

- **PY-09**: a crawler rewritten from synchronous requests to asyncio and
  aiohttp ran about **15x** faster on the same hardware. The work was pure
  waiting, so a single event loop beat everything.
- **PY-01**: Instagram disabled the cyclic GC in one service because
  copy-on-write pages from `fork` were being copied on GC writes. The lesson
  is about `multiprocessing`'s hidden cost: forking a big Python process and
  then mutating shared objects quietly un-shares the memory.
- **PY-06**: the same fork + reference-counting war story from another team:
  copy-on-write saves memory only until the first refcount bump.
- **PY-11**: free-threaded Python 3.13 measured: real CPU parallelism in
  threads, with a single-thread slowdown - the trade is explicit now.
- **PY-08**: Instagram ran efficiency as a measurement program; concurrency
  choices there were made from profiler data, not folklore.

## Checks

1. Your service does image resizing (CPU) on upload. Threads, asyncio, or
   processes? What would you measure before deciding?
2. Why does `ThreadPoolExecutor` speed up 500 HTTP fetches but not 500 image
   resizes on CPython?
3. A forked worker inherits a 4 GB parent and the parent's RSS "grows" as the
   child runs. Explain with refcounts.
4. In eq. @eq-concurrency-ceiling, what is $N$ for 8 threads running pure
   Python CPU code on CPython 3.12?

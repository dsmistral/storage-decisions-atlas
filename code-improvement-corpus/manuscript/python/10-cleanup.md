---
title: "Resource cleanup: with vs try/finally vs contextlib vs async with"
number: 10
objectives:
  - name the three exits every cleanup path must survive
  - name the two switches that silently swallow an in-flight exception
  - choose between try/finally, with, @contextmanager, ExitStack, and async with
---

# Resource cleanup: with vs try/finally vs contextlib vs async with

*Decision point:* **DP-PY-8**.

## Hook

An exception vanishes. Not handled: vanished. The caller continues past the
line that raised, the traceback never appears, and the failure ships. The
entire culprit, from a real debugging session (case PY-22):

```python
@contextmanager
def bad():
    try:
        yield 'value'
    finally:
        return print('cleaning up')    # the return eats the exception
```

```python
with bad() as v:
    raise Exception('exception not raised!')   # it really is not
print("this code is reached")                  # ...and this runs
```

Cleanup code has the hardest job in the language: it must run on every exit
path, and it must not change what those paths mean. This chapter is about
the machinery that keeps both promises.

## The ways

**try/finally** - the primitive guarantee:

```python
f = open(path)
try:
    process(f)
finally:
    f.close()          # runs on normal exit, return, and raise
```

**with and a context manager class** - the bookkeeping moves into the object:

```python
class Locked:
    def __enter__(self):
        acquire(self.lock)
        return self.lock
    def __exit__(self, exc_type, exc, tb):
        release(self.lock)
        return False   # False/None: let the exception propagate

with Locked():
    ...
```

**@contextmanager** - the same contract, written as a generator:

```python
from contextlib import contextmanager

@contextmanager
def opened(path):
    f = open(path)
    try:
        yield f            # everything before yield is __enter__
    finally:
        f.close()          # everything after is __exit__
```

**contextlib helpers** - named, single-purpose tools:

```python
from contextlib import suppress, ExitStack

with suppress(FileNotFoundError):     # deliberate, named swallowing
    os.remove(tmp_path)

with ExitStack() as stack:
    files = [stack.enter_context(open(p)) for p in paths]   # N resources
```

**async with** - cleanup that must await:

```python
async with session.get(url) as resp:      # __aexit__ can await
    data = await resp.read()
```

## Why they differ

**try/finally is the raw guarantee, and it has a documented trap.** The
language reference says it plainly: "If the finally clause executes a
return, break or continue statement, the saved exception is discarded"
(Python reference, section 8.4, quoted in case PY-22). Cleanup runs, the
exception does not. The victim never reaches the caller, and PY-22's
author needed a `wtf.py` file and a blog post to believe it. Write the
survival condition as two switches:

$$ S = \neg r \wedge \neg e. $${#eq-exception-survival}

An in-flight exception survives the cleanup region only if $r$ is false
(the `finally` runs no `return`, `break`, or `continue`) *and* $e$ is false
(no `__exit__` returning truthy). PY-22 is the case $r$ = true; the `with`
statement's own documented suppression is the case $e$ = true ("if the
return value from `__exit__()` was true, the exception is suppressed").

**with moves the bookkeeping into the object.** The same cleanup logic is
written once, in `__exit__`, and every `with` site inherits it correctly:
acquisition, release, and the exception decision live in one reviewed
place. The class form is explicit; the `@contextmanager` form compiles a
generator into the same contract, with everything before the `yield` acting
as `__enter__` and everything after (typically in a `finally`) as
`__exit__`.

**The helpers name the intent.** `suppress(FileNotFoundError)` says "this
specific absence is expected" at the call site, which is the honest version
of what bare `except Exception: pass` pretends to do (chapter 06, case
PY-18: cleanup must be best-effort but never silent). `ExitStack` handles
the shape the syntax cannot: a number of resources known only at runtime,
each entered and reliably unwound in reverse order.

**async with exists because cleanup must await.** An event loop cannot run
a blocking `close()` inside `__exit__` without stalling everything (case
PY-09's whole asyncio rewrite was built out of `async with` boundaries), and
a sync `finally` in async code is how sessions and connections outlive
their requests.

**And the fork angle (case PY-06):** cleanup after `fork` is worse than
cleanup after exceptions, because the child inherited a snapshot of shared
state whose refcounts now diverge. Cleanup discipline and state discipline
are the same discipline.

![A with block has three exits (normal, return, raise) and cleanup runs on all of them; two switches can swallow an in-flight exception: a return/break/continue inside finally, and an __exit__ that returns truthy. Case PY-22 hit the first switch.](assets/fig-10-cleanup-exits.svg)

## Decision rule

- One known resource, one site → **`with`** (files, locks, connections,
  sessions).
- A runtime-known set of resources → **`contextlib.ExitStack`**.
- A deliberately ignored, named error → **`contextlib.suppress`
  (specific type)**; never a bare `except`.
- Async resources → **`async with`**, with awaits inside the exit path.
- Reach for bare **try/finally** when adapting an object that has no
  context manager; and whatever you write:
- **Never `return`, `break`, or `continue` inside `finally`** (eq.
  @eq-exception-survival, PY-22), and let `__exit__` return falsy unless
  suppression is the documented purpose.

## From the field

- **PY-22**: the vanishing exception: a `return` inside a `finally` in a
  `@contextmanager` silenced a raise, and even the author needed the
  language reference to believe it. The mechanism is not exotic; it is
  section 8.4.
- **PY-18**: the release that failed silently inside a `finally` (chapter
  06): same region, same lesson: cleanup is where visibility goes to die
  unless you design it in.
- **PY-09**: the asyncio rewrite lived on `async with` boundaries; in async
  code, cleanup that cannot await is cleanup that does not happen.
- **PY-06**: after `fork`, copy-on-write means the child's "cleanup" of
  shared objects mutates memory the parent still thinks it owns; cleanup
  and state discipline are one topic.

## Checks

1. Rewrite PY-22's `bad()` correctly. Which switch in eq.
   @eq-exception-survival did you turn off, and how can you prove the
   exception now survives?
2. You must open between 0 and 30 files depending on a config. Why is
   nesting `with` 30 deep wrong, and what is the right tool?
3. `__exit__` returns truthy "just to keep the log clean". Which chapter
   06 case predicted the outcome, and what will it cost?
4. In async code, a sync `finally` closes a network session. Why can that
   be worse than not closing it at all?

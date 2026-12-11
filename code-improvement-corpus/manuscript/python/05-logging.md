---
title: "Logging: print vs logging vs structured logs"
number: 5
objectives:
  - name the four costs inside one log call and where a gate belongs
  - choose between print, the logging module, and structured logs
  - sample high-volume events without losing the failures
---

# Logging: print vs logging vs structured logs

*Decision point:* **DP-PY-9**.

## Hook

A scraping pipeline processing about a million URLs a day starts spiking CPU
at peak hours. Profiling points at logging. The team does the natural thing:
they try a faster logging library. Then another. CPU barely moves. The fix
turned out to be free, and it was not a library (case PY-16, at the end of
this chapter).

Meanwhile, somewhere else, a developer adds `print("here 1")`,
`print("here 2")` to find a bug. It works in seconds. Both experiences are
true, and the difference between them is the subject of this chapter.

## The ways

**`print`** - the universal debugging tool:

```python
print(f"processing {url}")          # always costs full price, always stdout
```

**The `logging` module** - levels, handlers, formatters, built in:

```python
import logging
log = logging.getLogger("scraper")
log.info("processing %s", url)      # level-gated, configurable output
```

**Lazy `%`-args** - formatting pushed past the level gate (chapter 03):

```python
log.debug("payload %r", payload)    # if DEBUG is off, no string is built
```

**Structured (JSON) logs** - fields for machines, not text for eyes:

```python
log.info("fetch_done", url=url, worker_id=w, retries=r, status=code)
# emitted as: {"event": "fetch_done", "url": "...", "worker_id": 3, ...}
```

**A logging library** (`structlog`, `loguru`) - nicer ergonomics, and a
processor chain you can reorder:

```python
import structlog
log = structlog.get_logger()
log.warning("slow_fetch", url=url, elapsed=1.9)
```

**Sampling and dedup** - a policy, not a library: log 1% of routine
successes, every failure, and drop repeated identical events.

## Why they differ

One log call has up to four separate costs:

$$ C_{\text{call}} = C_{\text{gate}} + \mathbb{1}[\text{level on}] \cdot \left( C_{\text{format}} + C_{\text{serialize}} + C_{\text{emit}} \right). $${#eq-log-cost}

- $C_{\text{gate}}$: deciding whether the level is enabled. Nearly free.
- $C_{\text{format}}$: building the message string.
- $C_{\text{serialize}}$: turning fields into JSON.
- $C_{\text{emit}}$: writing to the stream, file, or network.

Everything in this chapter is about making sure a call stops at
$C_{\text{gate}}$ when it should.

**`print` has no gate and no choices.** It formats always, emits always, to
one stream that production infrastructure does not parse. It is perfect for
a two-minute local hunt and useless the moment two processes, two days, or
two people are involved: no timestamps, no levels, no off switch.

**The `logging` module separates the decision from the work.** Each logger
has a level, each handler a destination, each formatter a layout. A call
below the configured level should stop at the gate, paying nothing else.
That is only true if nothing expensive happens *before* the gate: pass lazy
`%`-args (`log.debug("payload %r", payload)`), not f-strings
(`log.debug(f"payload {payload!r}")`), or the string gets built even when
DEBUG is off (chapter 03).

**Structured logs move the parsing cost to write time.** Text logs are
cheap to write and expensive to answer questions with ("which worker, how
many retries?"). Structured logs pay a little more per event, at emit time,
to make every incident query a filter over fields instead of a guess over
prose. The debugging payoff compounds: attach `worker_id`, `trace_id`, and
retry counts to every event once, and every future incident starts with the
answer instead of a search.

**Libraries change the ergonomics, not the physics.** The same
$C_{\text{gate}} + C_{\text{format}} + C_{\text{serialize}} + C_{\text{emit}}$
model applies to `structlog` and `loguru`; what a library adds is control
over *where in the chain the gates go*.

![Where a log call spends its money: print always pays format and emit; the wrong chain serializes before the level filter drops the event; the right chain gates first and only passing events pay the expensive steps.](assets/fig-05-log-call-costs.svg)

## Decision rule

- Anything that must survive past development → **`logging`** (or a library
  on top of it). `print` is a scratchpad, not an instrument.
- Every disabled level must be genuinely free → **lazy `%`-args**, and put
  the level gate **before** all formatting and serialization.
- Machines or dashboards read the logs → **structured fields** at emit
  time: ids, statuses, counts, trace ids.
- High-volume routine events → **sample successes, keep every failure, and
  dedup repeats before serialization** (case PY-16).
- Logs cannot explain the latency → **stop adding prints and attach a
  sampling profiler** (case PY-10). Logs tell you what happened; a flame
  graph tells you where the time went.

## From the field

- **PY-16**: a scraping pipeline at about 1M URLs/day profiled logging as a
  real CPU cost. Switching libraries bought about **5%**; reordering the
  chain so filtering, sampling, and dedup happened *before* JSON
  serialization bought about **60%**. Quote from the write-up: "WHERE you
  filter matters more than WHAT library you use."
- **PY-08**: Instagram ran efficiency as a named measurement program. The
  logs are the floor of such a program: before you can profile, you need
  records of what the service actually did.
- **PY-10**: a FastAPI service with seconds-level latency that request logs
  could not explain: attaching py-spy to the live process found the real hot
  path. Logs and profilers answer different questions; use both.
- **Chapter 03** (DP-PY-2): lazy `%`-args are the same lesson from the
  string side: never pay for a message that will be dropped.

## Checks

1. A disabled `log.debug()` still costs measurable CPU in your service.
   Which of the four costs in eq. @eq-log-cost is being paid, and why?
2. Your team wants to replace the logging module with a faster library. What
   measured split (case PY-16) should you demand before approving the work?
3. You log every row processed in a 50,000-row batch job. What are the two
   cheaper policies, and what must survive them?
4. Why does `print` have no gate, and what three things does `logging` add
   that make the gate possible?

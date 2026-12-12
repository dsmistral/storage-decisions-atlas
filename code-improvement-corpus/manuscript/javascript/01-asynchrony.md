---
title: "Asynchrony: callbacks vs promises vs async/await"
number: 1
objectives:
  - explain what each asynchronous mechanism costs per operation, in promises allocated and microtask ticks
  - control concurrency explicitly instead of letting the syntax choose it for you
  - price the invisible tax of async instrumentation before shipping it
---

# Asynchrony: callbacks, promises, and async/await

*Decision point:* **DP-JS-1**.

## Hook

A database migration script, 50,000 records, written the elegant modern
way (case JS-16):

```js
await Promise.all(records.map(processRecord)); // "This should be fast!"
```

It took 8 hours and crashed the database with 500 concurrent connections.
The syntax was not the problem. The syntax is what made the problem: it
turns "run everything at once" into the path of least resistance, and
nothing in the line tells you that. Meanwhile, on the other side of the
world, the V8 team was measuring the *syntax itself*: they found that a
single `await` used to allocate two extra promises and burn at least three
microtask ticks, cut that to one tick, and along the way made `Promise.all`
8x faster (case JS-15).

So there are two cost stories in JavaScript asynchrony, and the folklore
only knows the first one. The syntax's per-operation overhead is real but
small and mostly engineered away. The shape you express with the syntax,
especially how many things run at once, is where programs actually break.

## The ways

**Error-first callbacks** - the original Node pattern: pass a function
that receives the error, if any:

```js
db.query(sql, (err, rows) => {
  if (err) return next(err);
  render(rows);
});
```

**Promises** - a value that arrives later, with combinators that express
concurrency deliberately:

```js
db.query(sql)
  .then((rows) => render(rows))
  .catch((err) => log(err));

const [user, orders] = await Promise.all([fetchUser(), fetchOrders()]);
```

**async/await** - the same promises, written top-down so it reads like
synchronous code:

```js
async function loadPage(id) {
  try {
    const user = await fetchUser(id);
    const orders = await fetchOrders(user);
    return { user, orders };
  } catch (err) {
    log(err);
  }
}
```

**Event emitters and streams** - callbacks that fire many times, not once;
consumed directly or with async iteration:

```js
req.setEncoding('utf8');
for await (const chunk of req) {   // one async function, no .on('data')
  body += chunk;
}
```

Callbacks do not die: they are still the right shape when an event happens
zero or many times (every `onClick`, every `'data'` chunk). Promises and
`await` are for events that happen exactly once.

## Why they differ

JavaScript runs your code on one thread. None of these mechanisms create
parallelism; they only differ in *how work gets scheduled back onto that
thread*, and in what each one makes easy.

**Tasks and microtasks.** The event loop runs one task (a timer, an I/O
completion) at a time. Promises do not wait for the next task: their
handlers go on a microtask queue that is emptied completely before the
next task runs. Every promise hop is a microtask tick. Callbacks schedule
nothing extra; they are the tick.

**The syntax's own overhead, measured.** Before 2019, each `await` cost
two extra promise allocations and at least three microtask ticks, because
the specification made the engine wrap the awaited value in a fresh
promise even when it was already one, then chain through an internal
"throwaway" promise (case JS-15). The V8 team removed the wrapper for the
common case (the value is already a promise) and patched the
specification so engines no longer need the throwaway promise: three
microticks became one. Between Node 7 and Node 10, `Promise.all` got 8x
faster and promise-heavy HTTP middleware frameworks measurably more
requests per second. The measured punchline of that campaign: after the
optimization, `async`/`await` outperforms the equivalent hand-written
promise chains. The abstraction became cheaper than the thing it
abstracted.

**The shape's cost, measured the hard way.** The number the syntax hides
is the concurrency cap $c$. For $N$ independent operations of duration
$T_{op}$, capped at $c$ in flight at once:

$$ T_{\text{wall}}(N, c, T_{op}) \;\approx\; \left\lceil N / c \right\rceil \, T_{op} $${#eq-concurrency-wall}

`Promise.all` over an array sets $c = N$: every operation starts at once.
Equation @eq-concurrency-wall says that minimizes wall time, and for a
handful of independent HTTP calls it does. But the operations' *targets*
also see concurrency $c$. A database handed 50,000 simultaneous inserts
does not get faster; it thrashes (case JS-16). Measured on 10,000
operations: unbounded `Promise.all` finished in 2 minutes but held 1.2 GB
of promises in flight; a cap of 10 took 8 minutes; batching in chunks of
100 took 6 minutes with 50 MB. The fastest-looking line was the one that
ate the machine.

**The invisible tax: instrumentation.** Everything that observes
asynchronous work (APM tracers, log correlation, `async_hooks`) hooks the
engine at each async resource. An *empty* `init` hook, doing nothing at
all, cost 69 percent more on a promise-heavy microbenchmark and roughly
2x on a stream-heavy one; a real framework served a third fewer requests
per second with it enabled (case JS-17). Unlike the syntax overhead,
nobody engineered this one away: it scales with how much async work you
do, so it is a production cost, and it lands on code that looks identical
in a profile.

![Two measured costs that the syntax hides. Left: an empty async_hooks instrumentation hook, doing nothing, slows promise-heavy work by 69 to 112 percent (milliseconds, Node 8.9.4). Right: 10,000 operations run three ways; unbounded Promise.all is fastest in minutes and catastrophic in memory (1.2 GB vs 50 MB).](assets/fig-01-async-costs.svg)

## Decision rule

**First, decide the shape; then pick the spelling.**

- **Top-down logic, one result at a time**: `async`/`await`. It reads in
  order, `try`/`catch` works, stack traces follow the awaits, and since
  the microtick fix it is the *fastest* spelling too (case JS-15).
- **Independent operations, small $N$, distinct targets** (five service
  calls, a cache warm-up): `Promise.all`. This is the one place promises
  are not just allowed but required: `await` in a loop would serialize
  what could overlap, turning @eq-concurrency-wall into $N \cdot T_{op}$.
- **Independent operations, large $N$, shared target** (bulk inserts,
  crawls, migrations): still promises, but with an explicit cap: batched
  loops or a concurrency limiter (case JS-16). The cap is a design
  decision, so write it down in code.
- **Order matters, or the target needs backpressure** (streams, rate
  limits, memory): a sequential `for...of` loop with `await`, or
  `for await...of` over the stream.
- **Events that fire many times** (clicks, socket data): callbacks or
  event emitters. A promise resolves once; forcing it onto repeated
  events loses events.
- **Error handling**: promises reject; unhandled rejections crash modern
  runtimes. With combinators, decide whether one failure should kill the
  batch (`all`) or not (`allSettled`), per case JS-16.

And whatever tracer or profiler you bolt on, measure before and after
(case JS-17): the tax is proportional to async volume, which is exactly
the code you are trying to speed up.

## From the field

- **JS-15** (primary): the V8 campaign that made async/await cheap: the
  three-microtick `await` reduced to one, the throwaway promise removed
  from the spec, `Promise.all` 8x faster, frameworks faster on real
  request loads. Proof that "abstractions are slow" is a dated claim, not
  a law.
- **JS-16** (secondary): the 8-hour migration that crashed its database
  with unbounded concurrency; the 10,000-operation comparison of
  unlimited, capped, and batched execution (2 min/1.2 GB, 8 min/200 MB,
  6 min/50 MB); the rules for when a plain loop beats `Promise.all`.
- **JS-17** (primary): Benedikt Meurer's measurement of `async_hooks`:
  an empty init hook costs 69 percent on doxbee, ~2x on a stream
  benchmark, and a third of a framework's throughput. The instrumentation
  tax, quantified.
- Cross-reference: **JS-01** and **JS-02** bound this chapter from the
  other side: the single JS thread is the budget (Discord's win came from
  moving work *off* it), and the engine keeps only code it can reason
  about. Asynchrony decides *when* work runs; the thread decides *how
  much* can run at all.

## Checks

1. A code review rejects `Promise.all` "because it crashed our database
   once." Using @eq-concurrency-wall and case JS-16, state precisely when
   that fear is justified and when it is not.
2. Why did making `await` skip microticks start as a bug in Node 8 and
   end as a specification change? What does that tell you about where the
   cost of an abstraction lives?
3. Your APM vendor's tracer uses `async_hooks`. Your service does heavy
   streaming. Using case JS-17, what throughput loss should you expect,
   and how would you measure it before rollout?
4. Rewrite `const results = []; for (const u of users) results.push(await
   fetchUser(u));` to run concurrently, then defend or reject the rewrite
   for a workload of 10 users vs 10 million users.

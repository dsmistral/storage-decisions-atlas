---
title: "Caching: the bet you place on every read"
number: 4
objectives:
  - price a cache as a bet: round trip plus miss cost against recompute cost
  - design the miss and failure behavior before optimizing the hit path
  - treat invalidation and stampede control as the architecture, not configuration
---

# Caching: the bet you place on every read

*Decision guides:* **DG-14**, **DG-15**.

## Hook

Two titles from the corpus tell the whole story. "Redis Saved Us. Then
Redis Killed Us." (DG-14): the cache that rescued a slow system became
its bottleneck and its single point of failure. And Meta's caching
write-ups (DG-15), 2008 to 2022: fourteen years of turning a cache into
an architecture, with leases to stop stampedes and version-based
invalidation to keep the social graph consistent.

The difference between those two trajectories is not the product. It is
whether anyone priced the bet. A cache is a wager placed on every read:
that a round trip plus an occasional recompute beats a recompute every
time. Sometimes it does not, and the failure modes - a stampede when the
cache dies, a stale read that costs more than the computation - are all
miss-side events, which is exactly where most teams stop looking.

## The ways

**No cache** - recompute every read. The baseline the bet is measured
against.

**Local in-process cache** - a map next to the computation. No round
trip, no network failure mode; the costs move to memory and, on more
than one instance, to invalidation between copies.

**Remote cache (Redis, memcached)** - a shared tier: one copy of the
truth for many instances, at the price of a network round trip on every
operation and a new way to fall over.

**Cache with miss machinery** - the remote cache plus designed behavior
for the miss: leases that elect one refiller (DG-15's memcached leases),
async refills, explicit bounds on stale reads.

**Cache with consistency machinery** - the tier above: version-based
invalidation and explicit consistency guarantees, which is what Meta's
TAO added for the social graph (DG-15).

## Why they differ

**The bet, as arithmetic.** For a hit rate $h$, a round trip $C_{rt}$,
and a recompute cost $C_{recompute}$ (plus $C_{fill}$, the cost of
writing the result back):

$$ C_{\text{get}} \;=\; C_{\text{rt}} \;+\; (1 - h)\,\big(C_{\text{recompute}} + C_{\text{fill}}\big) \qquad\text{a cache only if}\;\; C_{\text{get}} \;<\; C_{\text{recompute}} $${#eq-cache-bet}

Two readings fall straight out of @eq-cache-bet. First, the cache pays
the round trip on *every* read, hit or miss, so cheap computations never
justify one: if $C_{recompute}$ is less than $C_{rt}$, the cache is the
bottleneck, which is DG-14's measured lesson ("Redis made things
slower"). Second, the bet's value is concentrated in $h$: a cache that
moves the hit rate from 99% to 90% has multiplied the miss term by ten.
Measure both sides - the hit-rate value and the added failure modes -
before and after, exactly as DG-14's rule states.

**Misses are the architecture.** The hit path is the easy 90%: a lookup
and a return. The design work is the other term. When a cached value
expires or the cache tier dies, every waiting request misses at once -
the stampede - and the "protection" layer dumps its whole load onto the
thing it was protecting. DG-15's leases are the measured answer at
fleet scale: on a miss, the cache grants one client the right to refill
and tells the others what to expect, so one recompute serves the crowd
instead of $N$ identical recomputes. Decide what happens on miss -
lease, async refill, or a bound on how stale a read may be - before
optimizing the hit path.

**Invalidation is the write path of caching.** Chapter 03's index trade
(@eq-index-trade) moved cost from reads to writes; a cache does the
same, and its write-path bill is invalidation: knowing *which* stored
values a mutation makes wrong. Meta's 2022 post (DG-15) is that bill
paid deliberately: version-based invalidation and async refills, with
explicit consistency guarantees, fourteen years after the first
memcached post - the same program still iterating. "Caching as
architecture" is this: the invalidation story and the failure story,
written down.

**Why the failure mode is worse than the baseline.** Without a cache, a
compute tier fails by slowing down. With an unhardened cache, the tier
fails by vanishing: $h$ goes to zero for every key at once, $C_{rt}$
becomes a timeout, and the recompute load arrives as a cliff. That is
the "then Redis killed us" half of DG-14 - the bet's downside is not
"no savings", it is the baseline cost concentrated into an instant.

![Left: the bet as arithmetic, the round trip paid on every read and the miss term multiplied as the hit rate drops. Right: the miss-side design, a stampede where every request recomputes versus a lease where one refills and the rest wait.](assets/fig-04-cache-bet.svg)

## Decision rule

- **Price the bet first**: with @eq-cache-bet, compare $C_{recompute}$
  against the round trip and fill costs at your measured hit rate. If
  the work is cheaper than the round trip, do not cache it (DG-14).
- **Design the miss before the hit**: leases or async refills for hot
  keys, an explicit stale-read bound where staleness is acceptable
  (DG-15).
- **Treat failure as the stampede question**: what does the origin see
  when the cache tier dies? If the answer is "everything at once", the
  cache is a single point of failure wearing a performance costume
  (DG-14).
- **Write down the invalidation story**: which mutations invalidate
  which keys, and what a reader may see in between; at scale this is the
  product (DG-15's TAO).
- **Match the tier to the need**: local for cheap-per-read volatile
  state, remote for shared truth, consistency machinery only when
  staleness has a measured cost.

## From the field

- **DG-14** (secondary, two linked war stories): caches that outlive
  their assumptions - hot keys, serialization overhead, round trips
  exceeding the work saved - and caches that become single points of
  failure.
- **DG-15** (primary, Meta 2008 + 2022): memcached at fleet scale
  (region pools, replication, leases against stampedes) and TAO
  (version-based invalidation, async refills, explicit consistency
  guarantees for the social graph).
- Cross-reference: chapter 03's index trade is the same lever shape with
  the tax on writes; chapter 01's escalation ladder supplies the gates
  (measure first, name the limit before the architecture change); DG-05's
  count-what-multiplies lens explains why a cache multiplies whatever it
  protects.

## Checks

1. Using @eq-cache-bet, compute which side wins when $C_{rt}$ = 2 ms,
   $C_{recompute}$ = 1 ms, and $h$ = 99%. What does that imply about
   caching "cheap" database lookups (DG-14)?
2. A cache's hit rate drops from 99% to 90% after a key-space change.
   Using @eq-cache-bet, by what factor did the miss term grow, and which
   system feels it first?
3. The cache tier dies at peak traffic. Describe what the origin
   experiences with (a) no miss machinery and (b) DG-15's leases. Why is
   (a) worse than never having had the cache?
4. Meta iterated on caching from 2008 to 2022 (DG-15). What does the
   2022 post add over the 2008 one, and what does that say about whether
   invalidation is configuration or architecture?

---
title: "The database escalation ladder: plan, index, concurrency model"
number: 3
objectives:
  - read the query plan before touching anything else, because the plan is the program
  - treat indexes as measured read-write trades, not free wins
  - match the database's concurrency model to the workload before blaming the engine
---

# The database escalation ladder

*Decision guides:* **DG-12**, **DG-17**, **DG-18**.

## Hook

Three fixes from the corpus, all measured, all in the same layer of the
stack:

- A missing index took an app from 120 ms to 4.8 s per request (DG-12).
- Adding the "obvious" index made one query 31x faster and production
  *slower* overall (DG-12).
- One word, `ANALYZE`, fixed a 126-second query in SQLite (DG-17).

The first says indexes are the cheapest fix in the building. The second
says they are also the most dangerous. The third says sometimes the
index was fine all along and the database was guessing. Chapter 01 gave
the general escalation ladder for any system; this chapter is that
ladder, filled in for the case where the system is a database, and the
wage of guessing is measured in orders of magnitude.

## The ways

When a database query is slow, the options on the table are:

**Add hardware** - bigger instance, more memory. Spends money to keep a
bad plan or a wrong architecture running at the same shape.

**Add an index** - the read path's favorite lever, and the write path's
tax bill.

**Fix the plan** - refresh statistics (`ANALYZE`), restructure the query,
read `EXPLAIN QUERY PLAN` and find out what the engine is actually
doing.

**Fix the concurrency model** - journal mode, busy handling, connection
discipline: is this engine configured for this workload's readers and
writers at all?

**Swap the engine** - the escalation of last resort, gated by chapter
01's structural-limit rule.

## Why they differ

**The plan is the program.** SQL declares *what* you want; the engine
chooses *how*, from statistics. When those statistics are stale or
missing, the engine can pick a cross join over your freshly created
index, and no amount of hardware fixes a plan that scans the wrong
rows. The measured shape of DG-17: correct schema, correct index,
terrible plan; the fixes were running `ANALYZE` (fresh statistics fixed
the 126-second query), reading the planner's actual choices, and in one
31-million-row case restructuring query and indexes for 168 s to 5 s.
The cheapest rung is information: `EXPLAIN` costs seconds and redirects
everything above it.

**An index is a two-sided lever.** It moves cost from the read path to
the write path. As a model, for $R$ reads, $W$ writes, and an index set
$I$:

$$ C_{\text{total}} \;=\; R \cdot C_{\text{read}}(I) \;+\; W \cdot \big(C_{\text{base}} + |I| \cdot C_{\text{idx}}\big) $${#eq-index-trade}

The missing-index war story is the $R \cdot C_{\text{read}}$ term
collapsing: 120 ms to 4.8 s per request until an index turned a scan
into a lookup. The 31x story is the third term winning: the query got
31x faster while production got slower, because every write now pays
$C_{\text{idx}}$ and the planner, offered a new option, chose plans that
hurt elsewhere. @eq-index-trade is why the rule is "measure before and
after", not "indexes are good": the lever has two sides, and which side
dominates is a property of your read-write ratio, which no index
recommendation knows.

**The concurrency model comes before the planner.** SQLite is not "a
small Postgres": it is an embedded engine with a single-writer model,
and its default journal mode, busy handling, and connection discipline
decide production behavior under concurrent load (DG-18). The recurring
failure in the war stories is expectations imported from client/server
databases colliding with that model. WAL mode (many readers + one writer
works well), sane busy timeouts, and connection discipline changed the
outcomes dramatically; the engine was never the problem. DG-18's rule
extends the ladder downward: the plan and the indexes matter only after
the right architecture.

**The ladder order is information-first.** Every rung below `EXPLAIN`
spends effort that the plan's output would have redirected; every rung
below the concurrency model risks tuning a query that the architecture
was going to make irrelevant. The shape matches chapter 02's GC ladder:
reduce and reconfigure before you replace, and let measurement, not
folklore, move you up a rung.

![The escalation ladder: read the plan, refresh statistics, treat the index as a two-sided read-write lever, fix the concurrency model, and swap engines last. The index rung is drawn as a lever with a read-path win and a write-path tax.](assets/fig-03-database-ladder.svg)

## Decision rule

- **First, read the plan**: `EXPLAIN` / `EXPLAIN QUERY PLAN` before any
  code, hardware, or index change (DG-17). If the index exists but is
  not used, stop: the problem is statistics or query shape, not schema.
- **Refresh statistics early**: `ANALYZE` is the cheapest measured fix
  in the corpus (a 126-second query fixed by one word, DG-17).
- **Add indexes as measured trades**: predict the win from the read
  side, price the write-path tax with @eq-index-trade, and verify both
  sides after (DG-12). An index that wins one query and slows the
  workload is a regression with good marketing.
- **Fix the concurrency model to fit the workload**: WAL for many
  readers + one writer; busy timeouts and connection discipline; a real
  server database for heavy multi-writer (DG-18).
- **Swap engines last**, gated by chapter 01's rule: name the structural
  limit the current engine cannot remove. "It is slow" is not a
  structural limit; "single-writer model cannot absorb N concurrent
  writers" is.

## From the field

- **DG-12** (secondary, three linked postmortems): the missing index
  (120 ms to 4.8 s) and the index that made production slower despite a
  31x query win; the two sides of @eq-index-trade in the wild.
- **DG-17** (primary + secondary): three independent stories with the
  same shape - correct schema, correct index, wrong plan; `ANALYZE`,
  planner education, and a 168 s to 5 s restructure at 31M rows.
- **DG-18** (secondary + primary docs): SQLite's single-writer model,
  WAL mode, and busy handling; the architecture rung.
- Cross-reference: chapter 01's escalation ladder (this is its database
  filling), chapter 02's GC ladder (reduce and reconfigure before
  replace), and DG-05's rule to count what is multiplied by volume -
  the write path is exactly such a multiplier.

## Checks

1. Using @eq-index-trade, explain how the same index can make one query
   31x faster and production slower (DG-12). What does the answer depend
   on besides the query?
2. A 126-second SQLite query is reported. In what order do you reach for
   hardware, `ANALYZE`, `EXPLAIN QUERY PLAN`, and a rewrite, and why is
   that order not just about cost (DG-17)?
3. A team deploys SQLite behind 200 concurrent users, sees lock errors,
   and proposes migrating to Postgres. Using DG-18, what should be
   checked first, and what would make the migration the right call?
4. Chapter 01 gates engine swaps on naming a structural limit. State the
   structural limit that would justify moving off SQLite, and contrast
   it with the failure mode DG-18's war stories describe.

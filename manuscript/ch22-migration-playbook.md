# Chapter 22: The migration playbook

## 1. Context: Part IV reads the how

Part IV reads the corpus by cause. Chapter 21 counted the why: behind the
twenty cases the survey reads whole, five real drivers, and technology choice
downstream of them. This chapter counts the how. The corpus's successful
migrations are not twenty different methods. They are one method, run at
different scales, with different tolerance for risk, and the survey states it
as a regularity, not a recommendation: "Every successful migration had the
same shape": dual writes → backfill → shadow reads with diffing → incremental
cutover (per tenant/shard) → rollback kept warm throughout. The survey's own
roll call names the dialects: "Slack's read-diffing, MyRocks' staged rollout
with InnoDB rollback replicas, Discord's checkpointed migrator, Shopify's
per-shop moves, and Dropbox's bidirectional S3↔Magic Pocket replication are
the same playbook in five dialects."

The book has been circling this method since Part I. Chapter 11 introduced
P19 and P20 as the matrix's two reading lenses. Chapter 13 read GitHub,
Shopify and Notion running vertical-first steps of it. Chapter 15 read the
engine swaps as its lowest-blast-radius instances. Chapter 16 read the
returns as the playbook run in reverse. Part III read what happens when steps
are skipped, and handed this chapter a debt to pay: Chapter 17's §6 pins the
restore-drill requirement as the playbook's "first rung"; Chapter 18's §6
adds the partition drill and the per-shard alarms; Chapter 19's §6 names four
rungs the playbook inherits from Part III's failures; Chapter 20's §6 states
that the playbook "is built on P19 and P20", with P20's fails-when as the
"reversibility gate". This chapter pays that debt, then §6 hands the
decision framework its inputs.

## 2. The five stages, and who ran each

The playbook's five stages, with the corpus rows that evidence each. Evidence
levels are the register's (FP = first-party, VP = vendor-published, PR =
press, SR = survey/register summary).

| Stage | What it does | Registered faces |
|---|---|---|
| Dual-write | every write lands on both old and new paths; neither is yet authoritative | Slack (dossier 5, survey), T07 Discord (FP), T03 DoorDash (FP), T19 Voucherify (FP) |
| Backfill | the existing data moves to the new path, bulk and verifiable | T07 Discord (FP), C54 Figma (FP), T19 Voucherify (FP) |
| Shadow-read diff | reads run against both paths; discrepancies are logged and fixed before anyone depends on the new path | Slack (dossier 5, survey), C55 Notion (FP), C54 Figma (FP), T03 DoorDash (FP) |
| Incremental cutover | authority moves per tenant, shard, or service, never all at once | C04 Shopify (FP), T23 Yelp (FP), T27 Bhoos (FP), C55 Notion (FP) |
| Rollback kept warm | the old path stays live and reversible until the new one has survived real traffic | C39 Dropbox (FP), C41 Facebook (survey dossier 18), T13/F09 NexusTrade (register) |

Three readings of the table. First, no stage has only one face: the playbook
is a corpus-wide pattern, not one team's habit. Second, the faces are not
one family: the register rows behind them run from relational in-place moves
(C04, C54, C55, T23, C41) through wide-column (T07), distributed SQL (T03),
document and key-value returns (T19, T27) to object storage (C39, T12); the
method is not relational-specific. Third, every face that sits in a failure chapter
(F09/T13) is there because the playbook's last stage was the one that
mattered: NexusTrade's two-week round trip is a success story about the warm
rollback, told by a chapter about a wrong choice.

## 3. The stages at the sources

**Dual-write.** Discord's Cassandra-to-ScyllaDB move began the way the survey
says: "We begin dual-writing new data to Cassandra and ScyllaDB and
concurrently begin to provision ScyllaDB's Spark migrator." DoorDash's
fulfillment-service migration labels the same step in its own diagram: the
caption reads "Execute dual read and dual write during migration". Voucherify
ran the stage as its whole strategy, per the post's own summary: "By running
MongoDB and Postgres side by side, syncing data gradually, and validating
changes as they happen, you can switch databases without users ever
noticing." And the survey's Slack dossier records the stage at its longest
duration: "A ~3-year incremental migration using double-writes and a parallel
read-diffing system comparing old and new paths", with the end state that
"Vitess now serves 99% of Slack's query load".

**Backfill.** Discord's first backfill plan was the vendor's: Spark,
estimated at three months. The team rewrote the migrator instead, and the
post's own arithmetic is the point: "It reads token ranges from a database,
checkpoints them locally via SQLite, and then firehoses them into ScyllaDB.
We hook up our new and improved migrator and get a new estimate: nine days!"
Figma's backfill ran inside the database: full logical replication, chosen
over filtered replication, per the register's C54 row. Voucherify's ran
through managed tooling, with transform triggers and Amazon's Database
Migration Service scripts named as its own numbered steps: "Applying
transform triggers", then "Running Amazon Database Migration Service scripts".

**Shadow-read diff.** Notion's word for the stage is its own: dark reading.
The post describes reads against both databases "(known as dark reading)",
then the diff: "We compared these records and discarded the sharded copy,
logging discrepancies in the process." The cost was priced and accepted:
"Introducing dark reads increased API latency, but provided confidence that
the switch-over would be seamless." DoorDash's milestone list names the same
stage in fewer words: "executing shadow reads and data comparisons". Figma
automated the predictive version: a "framework capable of predicting how live
production traffic would behave under different potential sharding keys", per
its databases-team post, so the diff ran before the backfill did. This is the
step the P-index singles out as "where migrations die" territory, and the
corpus's one first-party verification-independence rule comes from here:
Notion, again, "the migration and verification logic were implemented by
different people", because, in the post's own words, otherwise "there was a
greater chance of someone making the same error in both stages, weakening the
premise of verification".

**Incremental cutover.** Shopify's per-shop moves are the stage's canonical
face: the platform balances load "by migrating shops across shards", and the
post's promise is the register's own summary, "entirely online and with
virtually zero consumer-facing downtime". Yelp ran the increment per request
path rather than per tenant: "We then gradually switched requests to read
from MySQL, then switched the write logic to write to MySQL first, and
finally (several months later) turned off Postgres writes entirely and
cleaned up much of the code we had written." That sentence is the whole
playbook in one line: reads first, writes second, cleanup last, months
between the steps. Notion's re-shard ran the increment through its connection
pooler, swapping "Notion's live database cluster for a larger one without
taking downtime" and letting new logical shards "redirect them back to the
existing 32 shards and slowly migrate traffic over as we verified the
results". Bhoos ran the increment laziest of all, per the register's T27 row:
migration on next connect, per user, 20M+ items, no big-bang night.

**Rollback kept warm.** Dropbox built the return path first and used it as
the migration's road: the register's C39 row records reversibility as
first-class, T12 records the move as "deliberately reversible", and the
survey's cross-failure line carries the sentence this book has quoted twice
now: "for the initial migration out of S3 to Magic Pocket, we built the
ability to move data back and forth". Facebook's UDB staged its rollback at
the storage layer, per the survey's dossier 18: the swap kept "schema,
replication, tooling and application stack unchanged", with InnoDB rollback
replicas named in the P-index's P20 faces cell. And NexusTrade is the stage's
cautionary proof: the register's T13 row and the P-index's P20 faces both
record that the two-week round trip "survived only because the old path was
intact". The warm rollback is not paranoia. It is the difference between a
wrong choice and a catastrophe.

## 4. Where the playbook breaks: the rungs

The playbook has a failure mode, and the corpus states it as an equation.
ANALYSIS's P19 fails-when cell reads: "The playbook steps skipped = the
failure classes below". The survey's decision rules say the same thing as a
budget: "budget as much for the diff/verification tooling as for the data
move itself", because "the cases agree this is where migrations die". Part III
is, read from this chapter's side, a catalogue of skipped steps: F02, F04,
F05 and F06 are the restore path nobody verified (Chapter 17); F01 and F03
are the monitoring and the split-brain drills nobody ran (Chapter 18); F07
and F08 are the guardrail and the profile that did not exist (Chapter 19);
F09 through F12 are the decision-time checks of Chapter 20.

The chapters answered with rungs, and this chapter inherits them. Chapter
17's §6: the restore-drill requirement is the playbook's first rung. Chapter
18's §6: the partition drill and the per-shard alarms are rungs. Chapter 19's
§6 names four: restore drills, partition drills, runbook guardrails,
post-cutover profiling. Chapter 20's §6 adds the gate: P20's fails-when, "The
old path is dismantled at cutover", with the consequence that "the first
post-migration regression becomes unrecoverable", is the one step the
playbook may never skip, because a rollback that exists only in the plan is
not a rollback. The rungs are not extra work bolted onto the playbook. They
are the verification budget the survey prices, spent on the exact layers
where Part III's failures lived.

Verdict (assessment). The playbook's most important property is that it
scales down. The five-stage shape appears unchanged from Dropbox's exabyte
move to Voucherify's side-by-side sync; what scales is the tooling, not the
method. The corpus's failures concentrate in teams that treated a stage as
optional: the skipped diff, the unverified restore, the dismantled old path.
A team that cannot afford the verification budget of the playbook is not
ready to migrate, whatever the driver census says. That is a judgement about
evidence the corpus supports, and it is labelled an assessment because the
corpus contains no controlled trial of skipping steps, only the failures.

## 5. The patterns

**P19, the migration playbook.** The P-index states the rule: "dual writes →
backfill → shadow reads with diffing → incremental cutover per tenant/shard →
rollback kept warm", with fails-when "Any step skipped", "especially the
diff/verification tooling" (the fails-when's dash splits the two fragments), and
the survey's own phrase for what dies there, 'where migrations die'. The
registered faces: C01, C41, T07, C04. ANALYSIS's P19 row names the same faces
with their mechanisms: "C01/Slack (double-writes + read-diffing, 3 years),
C41 (staged + consistency checks), T07 (checkpointed Rust migrator, 9 days),
C04 (per-shop), C39 (bidirectional)". The R6 additions are first-party and
recent: "C54 Figma: shadow-planning", with the diff/predict step tool-automated, and "C55 Notion: dark reads with diffing,
AND migration vs.
verification logic implemented by different people", which ANALYSIS reads as
"first-party evidence that verification independence is a real step, not
paranoia". The survey's five dialects (Slack's read-diffing, MyRocks' staged
rollout, Discord's checkpointed migrator, Shopify's per-shop moves,
Dropbox's bidirectional replication) all sit in the faces.

**P20, reversibility is the survival requirement.** The P-index states the
rule as a date: "if your plan cannot return to the old system on day 60, it
is not a plan". Faces: C39, T13/F09, C41. ANALYSIS's P20 face cell reads "C39,
C41, T13/F09 (NexusTrade survived because old path intact)", and its
fails-when cell reads "F06: no out-of-domain backup = nothing to return to",
which ties the pattern back to Chapter 17's failure class. The survey's
cross-failure line is the pattern's warrant: "Wrong transitions are
survivable only with reversibility preserved", with Dropbox's bidirectional
replication, MyRocks' InnoDB rollback replicas and Slack's read-diffing named
as the preserved forms. P19 is the method; P20 is the reason the method
survives its own mistakes. Chapter 20's §6 said it as a gate, and §4 of this
chapter inherits that gate as the playbook's one unskippable step.

## 6. Spec state and what the chapter hands forward

BOOK-PLAN's row 22 titles this chapter "The migration playbook", and the
chapter map's line adds the pattern columns, "(P19 + P20)"; the plan's own
Patterns cell is empty, recorded per the Ch. 11 empty-cells convention, with
the map's columns governing. The plan's idea cell matches the survey's
decision rule at line 554, and its inputs cell, "P19, P20 firings", is what
§2 and §5 read. One sourcing note: the register's T03 row records DoorDash's
cutover as three attempts with a final lossless cut, verified live in
session 30; the authoring session's fetch of the Cockroach Labs page that
carried the "lossless reversion" wording returned a 142-character stub, and
this chapter's review re-fetch found the page live again with the span
verbatim, "ensuring easy and lossless reversion in the event something went
wrong", so the wording is now source-verified, with the authoring-session
drift noted; the DoorDash post's own milestones carry the mechanics. Forward pins: Chapter 23 turns the corpus's
hindsight into seven rules, with this chapter's playbook as the how behind
the rules and Chapter 21's driver census as the why; the appendices then
carry the register, the pattern index and the reading aids. The diagnostic exercise
below is the book's last one before that framework.

## Exercises

●○○ (read the stage table). For each of Slack, Notion and Yelp, name the
stage their registered evidence sits in, and say what the other four stages
were in their migrations. (Answer: Slack's read-diffing is the shadow-read
diff, with its ~3-year double-write as the dual-write stage and its online
splits re-sharding messages by channel ID as the cutover; Notion's dark reads with discrepancy
logging are the shadow-read diff, its re-shard's pooler redirect the
incremental cutover; Yelp's reads-first-then-writes sentence spans the
shadow-read and incremental-cutover stages, with its cleanup as the
post-cutover rung.)

●●○ (read the rungs). Name the four rungs the playbook inherits from Part
III, and for each, the failure class it guards against. (Answer: restore
drills guard the backup class of Chapter 17; partition drills and per-shard
alarms guard the distribution class of Chapter 18; runbook guardrails and
post-cutover profiling guard the process and verification classes of Chapter
19; and the reversibility gate of Chapter 20 guards against wrong choices
becoming unrecoverable ones.)

●●● (design). A team's driver census says cost at scale, and the target is
an engine swap with the same protocol. Which playbook stage can be shortest
for them, which must stay longest, and what does the corpus's
verification-independence rule require? (Answer: the dual-write and cutover
stages are cheapest when the protocol is shared, because neither the schema
nor the clients change, per the engine-swap twins of Chapter 15; the
shadow-read diff must stay longest, because the engine's internals differ
even when the wire protocol does not; Notion's rule requires the diff logic
to be built by someone other than the migration logic's author, or the
verification inherits the migration's blind spots.)

◆ (diagnostic). Take a migration your own team is contemplating. Write the
day-60 test from P20's rule: what, specifically, returns traffic to the old
system, who owns that path, and when was it last exercised? If the answer to
any of the three is nothing, the plan you have is not a plan; it is a
departure. Then check the rungs: which of the four does your verification
budget actually fund, and which is funded only in the document?

## Sources

The chapter's factual base is the register (`corpus/REGISTER.md`), the survey
(`corpus/SURVEY.md`), and ANALYSIS (`corpus/ANALYSIS.md`), verified across
sessions 1-45; the eight direct-quote pages were re-fetched and verified
verbatim from the live pages in this session:

- Yelp (T23): https://engineeringblog.yelp.com/2024/10/migrating-from-postgres-to-mysql.html
- Discord (T07): https://discord.com/blog/how-discord-stores-trillions-of-messages
- Notion, sharding (C55): https://www.notion.com/blog/sharding-postgres-at-notion
- Notion, re-shard (C55): https://www.notion.com/blog/the-great-re-shard
- Figma (C54): https://www.figma.com/blog/how-figmas-databases-team-lived-to-tell-the-scale/
- Shopify (C04): https://shopify.engineering/mysql-database-shard-balancing-terabyte-scale
- DoorDash (T03): https://careersatdoordash.com/blog/how-we-scaled-new-verticals-fulfillment-backend-with-cockroachdb/
- Voucherify (T19): https://www.voucherify.io/blog/how-we-moved-from-mongodb-to-postgres-without-downtime

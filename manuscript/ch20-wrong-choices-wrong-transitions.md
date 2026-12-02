# Chapter 20: Wrong choices, wrong transitions

## 1. Context: the decision layer

Part III's taxonomy closes here. Ch. 17 read the rows that died because their
copies could not restore (FC1); Ch. 18 read the rows that degraded because
distribution itself added failure modes (FC2); Ch. 19 read the rows where the
system worked and the procedure on top of it did not (FC3, FC4). This chapter's
four rows are failures of the decision itself. BOOK-PLAN's row 20 names the
idea: "The same species of mistake inside the dossiers: wrong design key, wrong
published justification, wrong \"purpose-built\" assumption, wrong architecture".

The rows are not new to the book, and this chapter does not re-read them.
F10's correction was Ch. 13's reading and Ch. 18's design-root paragraph;
F09's round trip and F11's RDBMS pair were read in Ch. 16 through the return
lens. What Ch. 16 and Ch. 18 read as recoveries and corrections, this chapter
reads as decisions: each row records a choice that was wrong when it was made,
in one of four species the register's class column names. The survey's hindsight
verdict gives the chapter its warrant: "most teams chose correctly for the tools
of their time" is the survey's own baseline, and against it, "The clearest
\"could have done better\" is Uber's Postgres-to-MySQL move", where "critics and
later Postgres releases suggest operational inexperience, not the engine, was
the binding constraint" ([corpus/SURVEY.md](#sources), principle 7).

## 2. The four rows

| Failure | Service | Year | The failure in one line | The wrong thing | Evidence |
|---|---|---|---|---|---|
| F09 | NexusTrade | 2025 | Mongo→TimescaleDB on a "purpose-built" assumption; the headline features fought the workload; back in two weeks | the buyer's assumption, adopted from marketing | SR |
| F10 | Slack | 2017-2020 (3-year correction) | whole-workspace-per-shard key became immovable hotspots; Vitess re-shard by channel | the design-time key choice | SR/FP |
| F11 | Uber's published justification | 2016 | engine-mechanics claims later largely erased by PG10+; the industry took the wrong lesson for years | the published story, not the move | FP/SR |
| F12 | Netflix | 2008 | the single Oracle box was a single point of failure; the site melted; the cloud migration followed | the architecture's topology | FP |

The evidence column is mixed, and the mix matters. F10, F11, and F12 are
first-party at the register's strength: the operator's own post, the operators'
own correction, the operators' own retrospective channels. F09 is
source-reliant: a solo author's failure report, the rarest species of document,
which is why the register keeps it and why the survey calls the report
"unusually honest about a failure most would never publish". Two of the seven
register URLs dead-fetch this session, as registered: the Ayende reply to Uber
(a 142-character block stub) and the Netflix slide deck (a 410-character stub);
their records are carried at register, ANALYSIS, and SURVEY level, marked where
used. The press channel for F12 is live and is quoted where it carries new
spans.

## 3. The mechanics, case by case

### Slack: the key chosen at design time (F10)

The register's row records the mechanism and the correction:
"Whole-workspace-per-shard assumption; corrected via Vitess re-shard by
channel". Ch. 18 read
the correction's mechanics and Ch. 13 read the migration whole; the design-time
error is this chapter's object. Its clearest statement is the operator's own,
posted on the HN thread by Slack's chief architect: "I was Chief Architect at
Slack from 2016 to 2020, and was privileged to work with the engineers who were
doing the work of migrating to Vitess in that timeframe." The sentence the
register's class label quotes from: "The assumption that tenants are perfectly
isolated is actually the original sin of early Slack infrastructure that we
adopted Vitess to migrate away from."

The comment's continuation is the part no earlier chapter needed: the wrong
assumption did not stay wrong quietly. "From some earlier features in the
Enterprise product (which joins lots of \"little Slacks\" into a corporate-wide
entity)" onward, "the idea that each tenant is fully isolated was increasingly
false." The product's own evolution refuted the design key, feature by feature,
years before the migration did. The survey's dossier 5 reads the species
precisely: "Could they have done better? Yes", "at design time, in 2014, by
choosing a finer sharding key (channel, not workspace)", and its deeper lesson
is the chapter's: "sharding keys are chosen long before the pain arrives, and
\"the tenant is the shard\" is the single most seductive wrong choice in SaaS."
ANALYSIS's P5 row marks the same cell: "F10 + Slack's own 3-year correction
(P19 discipline applied)". The cost side is already on the books from Ch. 18:
the year cell "2017-2020 (3-year correction)" anchors the fix, and the
correction post's own byline, December 1, 2020, closes it.

### Uber: the story that was wrong, not the move (F11)

Ch. 16 read the move: the outcome fine, the five published limitation bullets
("Inefficient architecture for writes", "Inefficient data replication",
"Issues with table corruption", "Poor replica MVCC support", "Difficulty
upgrading to newer releases"), and the 9.2-bug pair, where the trigger is
"During a routine master database promotion to increase database capacity, we
ran into a Postgres 9.2 bug" and the post's own correction is "The bug we ran
into only affected certain releases of Postgres 9.2 and has been fixed for a
long time now." The scope note is where the failure lives: the analysis is
"primarily based on our experience with the somewhat old Postgres 9.2 release
series", followed by the generalization that aged badly, and the sentence,
quoted whole, is a double generalization: "To our knowledge, the internal
architecture that we discuss in this article has not changed significantly in
newer Postgres releases, and the basic design of the on-disk representation in
9.2 hasn't changed significantly since at least the Postgres 8.3 release (now
nearly 10 years old)." The second clause extends the first's claim backward,
not just forward: the post stakes its analysis on an architecture declared
stable across a decade of releases.

The register's F11 row is the adversarial record: "Engine-mechanics claims
(PG 9.2 era) later largely erased by PG10+; conflated engine limits with ops
inexperience; industry took wrong lesson for years". The Ayende reply is the
registered critic's channel and dead-fetches as registered, so the critics'
position rides at register and ANALYSIS level, exactly as in Ch. 16. ANALYSIS's
P8 row supplies the pairing that gives F11 its meaning: "C62 Yelp: the honest
mirror of F11", where Yelp "moved a product DB to org-standard MySQL because
the team lacked deep Postgres expertise and said so plainly; Uber's
same-direction move aged badly because it conflated engine mechanics with ops
inexperience." The survey's dossier 14 lands the verdict this chapter's class
label names: "the outcome was fine; the justification conflated engine limits
with ops inexperience, and the industry took the wrong lesson from it
(\"Postgres doesn't scale\") for years." The move was a P8 decision, sound on
the pattern's own terms; the published story is the wrong thing, which is why
the register files the row under wrong communication and why the chapter keeps
the two apart.

### NexusTrade: the marketing assumption, measured on someone else's queries (F09)

The register's row: "Mongo→TimescaleDB on \"purpose-built\" assumption;
continuous aggregates + compression fought the workload; back in two weeks;
Mongo native time-series collections cheaper". The post's title says the shape
of it: "I went through hell and back migrating to TimescaleDB. I didn't last
two weeks." The premise is stated with disarming honesty: "So when I was having
performance problems with my historical backtest data, I assumed it was because
it wasn't \"purpose-built\". I decided to throw the baby out with the bathwater,
and undergo a crazy migration to TimescaleDB to make my app lightning fast and
more scalable." The register's evidence level, SR, is the honest label for a
post that is itself the instrument: the author's benchmark script and its
results are the only measurement in the record.

The two headline features are the two failures. Compression: the section
heading "The compression I dreamed about became my nightmare", the recurring
error "tuple decompression limit exceeded by operation", and the author's
summary, "For a time-series database that promised 90%+ data compression, this
bummed me out, but it wasn't a deal-breaker." Aggregates: "Another core feature
that I was promised was continuous aggregates", and the workload verdict,
"My configured continuous-aggregate refresh path did not suit backtests that
generated historical data in bulk and needed results immediately." The live
page carries the author's own scoping note in the same paragraph as that
verdict, "This is an implementation and workload result, not a prohibition on
aggregates for every backtesting system", a caveat the register's summary does
not include; it strengthens exactly the honesty the survey praises. The exit
and the lesson are the author's: "Two weeks into the trial, I
returned to MongoDB and avoided the planned $590 monthly separate Timescale
instance", then, "A shiny tool isn't necessarily better at the job, but it can
easily be more expensive. TimescaleDB has so much documentation and praise
regarding continuous aggregates and columnar compression, and these ended up
being some of the features that messed with me the most!" The discovery that
stings is the one the register's last cell records: "I started this project in
late 2020, while I was a junior engineer, and I didn't know MongoDB really had
time-series collections." The ending: "In the end, I found what I was looking
for right where I started", "with MongoDB."

### Netflix: the single box (F12)

The register's row: "Multi-master replication issue melted the site;
\"couldn't ship DVDs for ~3 days\"; triggered the cloud migration". The slide
deck that carried the outage story dead-fetches as registered, so the melt-down
record rides at register level, quoted from the register row above; the year
cell is the register's own, 2008, the survey's dossier 3 dating the same event.
The live press channel carries the architecture lesson in the operators' own
words. Adrian Cockcroft, on the topology: "We had a single data center, which
meant we had a single point of failure", and on the pressure, "We were
approaching limits on traffic and capacity". The decision sentence is the
chapter's thesis in miniature: "We knew we had to get out of the data center,
so we could keep running and keep growing", the comma the source keeps as the
sentence continues. The anti-pattern, stated by the
same voice from the other side: "which is only convenient until it fails", and
"And because these databases are expensive, you tend to put everything in
there. Then everything fails at once." The repair's shape is the sentence the
register's class column is about: "They tend to break at different times, so
you're losing small pieces of the system, rather than the whole system at
once." The engine choice is reported at source: "solutions like Oracle don't
run very well on virtualized hardware … the architecture of Cassandra and the
availability and consistency tuning and scalability made it a clear choice"
(Christos Kalantzis, Netflix's manager of cloud and platform engineering). The
article's own frame dates the migration's completion: "Netflix launched its
streaming service in 2007, using the Oracle database as the back end", and by
its writing the company is "nearly complete in its migration from Oracle to the
NoSQL database Cassandra, improving availability and essentially eliminating
downtime incurred by database schema changes."

## 4. What the four share: the decision was the failure

| Row | The wrong thing | Where the error lived | The cost |
|---|---|---|---|
| F10 | the shard key's granularity | a design-time choice, made years before the pain | a 3-year correction |
| F11 | the published justification | a communication layer nobody re-checked | an industry-wide wrong lesson for years |
| F09 | the "purpose-built" assumption | a buying premise adopted unmeasured | two weeks and a planned $590/month avoided |
| F12 | the single-box topology | an architecture with one failure domain | the site down, ~3 days of DVDs unshipped |

Read side by side, the rows share one property: each error was cheapest to
avoid before it was made. A finer key in 2014 (survey dossier 5's counterfactual),
a scoped post in 2016, a benchmark on your own queries before the trial, a
second failure domain in 2008: all decisions, all free at the moment they were
needed. What distinguishes the rows is where the error surfaced. F10's surfaced
as load; F09's surfaced as two features that fought back; F12's surfaced as an
outage; F11's never surfaced at Uber at all. It surfaced in the industry that
read the post, which is why the register's class column says wrong
communication and not wrong choice: the choice worked, the story did not.

The class's verdict (assessment): the decision layer is the cheapest layer to
fix and the last one teams instrument. Part III's earlier classes have drills
and guardrails to point at (restore drills, partition drills, profiling,
runbook floors); the decision rows have patterns instead, and the patterns are
cheap: measure on your own queries, publish only what a critic could not
re-frame, choose the key for the load you will have, never let the plan have
one failure domain. The survey's cross-failure line closes the set: "Wrong
transitions are survivable only with reversibility preserved (NexusTrade, plus
Dropbox's bidirectional replication, MyRocks' InnoDB rollback replicas, Slack's
read-diffing)", and "Every case in this report that kept a way home either used
it or was glad it existed." F09's author used the way home inside two weeks;
that is the pattern working, not the decision being right.

## 5. The patterns: FC5, P8, P20

**FC5, purpose-built is marketing until measured**, at P-index grain:
"\"Purpose-built\" is marketing until measured on your queries", with F09 as
the registered face. ANALYSIS's cell carries the mechanism: "FC5 purpose-built
marketing: F09 (continuous aggregates fought the workload)". The operator's own
lesson sentence is the rule restated by the person who paid for it: "A shiny
tool isn't necessarily better at the job, but it can easily be more expensive."

**P8, team size is an architectural input**, at P-index grain: "Team size is an
architectural input: the engine your small team can operate wins", with faces
C05, C02, C03. Its fails-when is F11's species: "Used to excuse avoidable
learning: skill justified a move whose published mechanics were overstated
(F11, Uber)". Ch. 16 supplied the pair's faces; this chapter's addition is the
boundary the fails-when draws: skill may justify a move, but the published
mechanics must survive the critic's read, and Yelp's plain statement of the
skill reason (ANALYSIS's P8 row, quoted in §3) is what passing the same test
looks like.

**P20, reversibility is the survival requirement**, at P-index grain: "if your
plan cannot return to the old system on day 60, it is not a plan", with faces
C39, T13/F09, C41. Its fails-when splits at its dash into the register's two
halves: "The old path is dismantled at cutover", "the first post-migration
regression becomes unrecoverable". ANALYSIS's P20 row reads F09's face
exactly: "C39, C41, T13/F09 (NexusTrade survived because old path intact)".
The two-week return is the pattern's live receipt: the decision was wrong, the
reversibility was right, and the author ended cheaper than the plan they had
avoided, per the register row's last cell.

## 6. Spec state and what the chapter hands forward

**Spec state.** BOOK-PLAN's row 20 schedules "F09, F10, F11, F12" with patterns
"FC5, P8, P20"; the chapter map's line reads "Ch. 20 Wrong choices, wrong
transitions" followed by "F09, F10, F11, F12". Failures AGREE exactly; the map's
line omits the pattern columns, the same divergence first recorded at Ch. 13
(session 29) and standing per the convention that has governed every such flag
since Chapter 6. The row's title in the plan is "Wrong choices, wrong
transitions"; this chapter's headline follows it. F10's double home is by
record: Ch. 18's plan row schedules it with FC2 and P5, the map's Ch. 18 line
omits it, and this chapter owns the register row per the map, extending without
rewriting the two earlier readings. Sources: all seven URLs are register rows
and were fetched fresh this session (Ayende and the Netflix slide deck
dead-fetching at their registered stub sizes, 142 and 410 characters); no
non-register sources were needed.

**Forward pointers.** Part III closes; Ch. 21's driver census reads the
register rows' driver columns across the whole corpus, where this chapter's
rows supply the negative faces (F10's correction driver is the design key
itself, per the register row and the survey's dossier 5 motivation; F12's move
is availability after the SPOF, per the register row's "triggered the cloud
migration"; F09's return is priced by the register row's last cell, the cost
the "purpose-built" premise ignored), and F08's driver remains the census's
cleanest entry, none, per Ch. 19 §6. Ch. 22's playbook is built on P19 and P20, and
P20's fails-when, quoted in §5, is the playbook's reversibility gate. Part IV
then reads the five real drivers against every Part I to III row at once.

## Exercises

●○○ (read the evidence column). The four rows carry SR, SR/FP, FP/SR, and FP.
For each row, say what a reader may assert from its class, and where the row's
weakest link sits. (Answer: SR means the record is one self-reported source, so
F09's mechanics rest on a single author's account and its benchmark; SR/FP for
F10 means the operator's own post plus the operators' own correction, so the
mechanism and the fix are both first-party; FP/SR for F11 means the post itself
is first-party but the failure is what happened around it, carried at register
and ANALYSIS level because the critic's channel dead-fetches; FP for F12 means
the operators' own channels, though the outage's "~3 days" figure rides on the
dead-fetched slide deck via the register row.)

●●○ (separate the species). A team buys a "purpose-built" engine, is bitten by
exactly the marketed feature, and returns. Which of this chapter's rows is the
registered face, and why is F10 a different species even though both are wrong
choices? (Answer: F09, FC5's registered face; the error is an unmeasured buying
premise. F10's error is a design key chosen with full information about the
tenant and no information about the load's future shape; the tenant-is-the-shard
assumption is seductive because it is true at birth, which is why ANALYSIS's P5
row and the survey's dossier 5 put it at design time, 2014, not purchase time.)

●●● (design the decision review). A team is about to (a) choose a shard key,
(b) publish a migration post, (c) trial a purpose-built engine. Draft the
decision-time checks this chapter's four rows imply, one per row, in the
pattern grain. (Worked answer: for (a), F10's rule, project the key against the
features that will falsify tenant isolation and the load that will outgrow the
coarse unit, per the survey's "chosen long before the pain arrives"; for (b),
F11's rule, scope the claims to the version measured and let a critic's
re-framing survive, per ANALYSIS's P8 row and Yelp's plain-language mirror; for
(c), FC5's rule, benchmark the marketed features on your own queries before the
trial converts, per the NexusTrade premise and its author's own lesson
sentence; and underneath all three, P20's gate, keep the old path intact until
the return window has closed.)

◆ (pattern diagnostic). A widely-read post blames the engine for an outcome
that later releases erased. Which row's species is it, and what would the
register's adversarial record look like? (Answer: F11, wrong communication. The
register's pattern is visible in its own row: the mechanics claims dated to the
era, the conflation named, the industry lesson recorded as the damage. The
control is the same-direction move published plainly about skill, Yelp's T23,
whose register row says "the honest mirror of T11/F11". The wrong response is to
refight the engine choice; the right one is to date-stamp the mechanics and
separate the decision's justification from its outcome.)

## Sources

All URLs byte-copied from `corpus/REGISTER.md`:

- F09 NexusTrade (SR): https://nexustrade.io/blog/i-went-through-hell-and-back-migrating-to-timescaledb-i-didnt-last-two-weeks-20251003
- F10 HN comment (SR): https://news.ycombinator.com/item?id=27199229
- F10 Slack engineering (FP): https://slack.engineering/scaling-datastores-at-slack-with-vitess/
- F11 Uber engineering (FP): https://www.uber.com/us/en/blog/postgres-to-mysql-migration/
- F11 Ayende reply (dead-fetch, registered): https://ayende.com/blog/175137/re-why-uber-engineering-switched-from-postgres-to-mysql
- F12 Netflix slides (dead-fetch, registered): https://www.slideshare.net/jasedbrown/cassandra-from-the-trenches-migrating-netflix-10586521
- F12 InfoWorld (press channel): https://www.infoworld.com/article/2171162/big-movies-big-data-netflix-embraces-nosql-in-the-cloud.html

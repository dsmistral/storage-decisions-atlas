# Chapter 19: Process and verification failures

## 1. Context: the store was fine; the procedure was not

Part III now holds three shapes of failure. Ch. 17's rows died because their
copies could not restore; Ch. 18's rows degraded because distribution itself
added failure modes nobody owned. This chapter's two rows share a third shape:
the system worked, and the failure came from a procedure layered on top of it.
The BOOK-PLAN's row 19 names the idea: "Runbooks are code (guardrails,
interlocks); post-migration verification must profile the new engine's
internals". The survey's cross-failure statement gives FC3 its warrant in one
sentence: "Migrations regress in the unprofiled layer (Cloudflare): budget for
post-cutover profiling with the new engine's own tooling, not the old
dashboards" ([corpus/SURVEY.md](#sources), "The pattern across all failures").

The two rows split the idea in half. F07 is a process failure: an established
playbook, a single mistyped input, and no guardrail that could refuse the
command. F08 is a verification failure: a migration that completed, hardware
dashboards that stayed green, and a bottleneck that had moved into the engine's
own internals. ANALYSIS's cells give each its mechanism: "FC3 unprofiled layer:
F08 (lock contention invisible in hardware metrics)" and "FC4 runbooks-as-code:
F07 (playbook command over-removed servers; status page on S3)".

One thread arrives from Part I as a debt to pay. Ch. 5 opened F08 as the FC3
teaser, quoting the diagnosis line and promising "The full post-mortem lives in
Chapter 19"; this chapter reads it whole. Another thread ties back to Ch. 18:
where distribution's failure modes were unowned, this chapter's failures belong
to procedures that were trusted but never guarded. And Ch. 17's FC1 rule
already made the pattern visible in miniature: a backup that has never been
restored is a procedure that has never been tested.

## 2. The two rows

| Failure | Service | Year | The failure in one line | What the procedure lacked | Evidence |
|---|---|---|---|---|---|
| F07 | AWS S3 | 2017 | a playbook command, given a mistyped input, removed more servers than intended; us-east-1 S3 down roughly four hours | removal guardrails and an interlock that refuses capacity-removal below minimums | FP |
| F08 | Cloudflare | 2025 | post-ClickHouse-migration billing aggregation slowed while every hardware metric stayed normal; the bottleneck was lock contention in the query planner | post-cutover profiling of the new engine's internals, not the old dashboards | FP |

The evidence column is first-party at full strength: F07 is AWS's own
post-mortem with its command, its timeline, and its remediation; F08 is
Cloudflare's own engineering post with its flame graphs, its patches, and its
upstream contribution. Press enters only for the cost estimate, marked as
third-party below.

## 3. The mechanics, case by case

### AWS S3: the playbook that could not refuse (F07)

The post-mortem's opening sequence carries the whole class: "The Amazon Simple
Storage Service (S3) team was debugging an issue causing the S3 billing system
to progress more slowly than expected. At 9:37AM PST, an authorized S3 team member using an established
playbook executed a command which was intended to remove a small number of
servers for one of the S3 subsystems that is used by the S3 billing process."
The failure is one input, in one command, run by an authorized person doing
authorized work: "Unfortunately, one of the inputs to the command was entered
incorrectly and a larger set of servers was removed than intended. The servers
that were inadvertently removed supported two other S3 subsystems." The post
names both: "One of these subsystems, the index subsystem, manages the
metadata and location information of all S3 objects in the region. This
subsystem is necessary to serve all GET, LIST, PUT, and DELETE requests. The
second subsystem, the placement subsystem, manages allocation of new storage
and requires the index subsystem to be functioning properly to correctly
operate."

The outage arithmetic is the post's own: "Removing a significant portion of
the capacity caused each of these systems to require a full restart. While
these subsystems were being restarted, S3 was unable to service requests."
Recovery finished at "1:54PM PST. At this point, S3 was operating normally."
From 9:37AM to 1:54PM is four hours and seventeen minutes, which is the
dossier's "roughly four hours" with the rounding visible. The blast radius was
the region's dependency graph, quoted whole: "Other AWS services in the
US-EAST-1 Region that rely on S3 for storage, including the S3 console, Amazon
Elastic Compute Cloud (EC2) new instance launches, Amazon Elastic Block Store
(EBS) volumes (when data was needed from a S3 snapshot), and AWS Lambda were
also impacted while the S3 APIs were unavailable."

The status-page detail the register preserves is in the post, verbatim: "we
were unable to update the individual services' status on the AWS Service
Health Dashboard (SHD) because of a dependency the SHD administration console
has on Amazon S3." AWS routed around it ("we used the AWS Twitter feed
(@AWSCloud) and SHD banner text to communicate status") and then removed the
co-location permanently: "we have changed the SHD administration console to
run across multiple AWS regions." The remediation is the guardrail lesson in
the company's own words: "in this instance, the tool used allowed too much
capacity to be removed too quickly. We have modified this tool to remove
capacity more slowly and added safeguards to prevent capacity from being
removed when it will take any subsystem below its minimum required capacity
level." That sentence is FC4's design pattern stated by the operator who
needed it: the interlock is a floor check, and the rate is a control, not a
courtesy. AWS added that the same audit runs everywhere: "We are also auditing
our other operational tools to ensure we have similar safety checks."

The cost estimate is third-party and stays labelled: NPR reported the outage
with the title "Amazon And The $150 Million Typo" and the framing "Amazon says
a mistyped command caused a widespread outage in its cloud computing service
on Tuesday that disrupted websites across the Internet for hours", adding that
"it took about three hours to get some of the system back up, and more than
four hours before the S3 system was back to normal". The $150M figure is a
carry with its chain stated: NPR quotes The Wall Street Journal reporting that
the outage "cost companies in the S&P 500 index $150 million, according to
Cyence Inc., a startup that specializes in estimating cyber-risks." Note the
framing gap the register handles: the press says "typo"; AWS's own record says
one input "was entered incorrectly", and the deeper record is that no input
validation or capacity floor stopped the command. A typo is the trigger; the
missing interlock is the failure.

### Cloudflare: the dashboard that stayed green (F08)

Ch. 5's teaser quoted the diagnosis and deferred the story; here is the whole
chain. The migration: "We began the migration in January 2025. Using
ClickHouse's Merge table feature, we combined the old and new tables, writing
all new data to the new partitioned table while the old data aged out." The
regression: "Two months later, in late March 2025, our billing team reported
that their daily aggregation jobs were slowing down. These jobs are
time-critical; if they don't finish, bills don't go out." The stakes, from the
post's opening: the pipeline "powers hundreds of millions of dollars in usage
revenue", over "a hundred petabytes of data across a few dozen clusters."

The verification gap is the quote the register preserves: "All the usual
suspects looked clean: I/O, memory, rows scanned, parts read. Everything we
would normally check when a ClickHouse query is slow appeared to be normal."
The diagnosis required the new engine's own forensics, not the old dashboards:
"The problem wasn't CPU-bound work; it was massive lock contention. More than
half of our query duration was spent waiting to acquire a single mutex
(MergeTreeData) that protects the table's list of parts." The cure is three
patches, contributed upstream in the post's own record: "After seeing these
massive savings internally, we decided to bring these changes to the
community. After some small design iterations with the maintainers at
ClickHouse Inc., we got the changes merged under PR #85535" and "They have
been available since ClickHouse version 25.11." The response discipline is
what the dossier singles out as exemplary: root-cause to the lock, patch
upstream, and keep the migration reversible with the Merge-table coexistence
quoted above.

## 4. What the two share: the trusted layer nobody re-checked

Read side by side, the rows split along the axis the BOOK-PLAN's idea names:
which trusted layer went unverified?

| Row | The trusted layer | What re-checking it would have required | The moment it fired |
|---|---|---|---|
| F07 | the playbook and its tool | capacity floors, removal rate limits, input validation in the tool itself | 9:37AM PST, February 28th, 2017 |
| F08 | the post-migration performance profile | flame graphs and planner profiling on the new engine's internals, not hardware counters | late March 2025 billing cycle |

F07 is the older and harsher lesson: the procedure had survived every prior
use, and its tool had no floor. F08 is the subtler one: the verification suite
that would have caught the regression existed, but it was aimed at the
workload's hardware counters, and the bottleneck had moved to a layer those
counters cannot see. The class's verdict (assessment): both failures are
failures of verification debt, and both were cheap to have prevented relative
to what they cost, a floor check in one case and a profiling run in the other;
what made them likely is that the trusted layer had worked for so long that
re-checking it felt like waste. The frontier against Ch. 17 and Ch. 18 is now
visible at Part III's edge: backups need restore drills (FC1), distribution
needs partition drills (FC2), and procedures need guardrails and post-cutover
profiling (FC3, FC4). One discipline, four rungs.

## 5. The patterns: FC3 and FC4

**FC3, the unprofiled layer**, at P-index grain: "Migrations regress in the
unprofiled layer", with F08 as the registered face. ANALYSIS's cell carries
the mechanism: "FC3 unprofiled layer: F08 (lock contention invisible in
hardware metrics)". ANALYSIS's operations row names the family's second
lesson, C52, Tinybird's five-year ClickHouse record where "memory budgets and
external sorts are the settings that bite at petabyte scale", the same
lesson's slow cousin: the settings layer, like the planner, is inside the
engine, and neither shows on a hardware dashboard. The survey's generalization
is the chapter's warrant, quoted in §1.

**FC4, runbooks-as-code**, at P-index grain: "Runbooks and automation are code
and need guardrails", with F07 as the registered face. ANALYSIS's cell carries
the mechanism: "FC4 runbooks-as-code: F07 (playbook command over-removed
servers; status page on S3)". The survey's dossier 29 states the rule and both
of its corollaries: "Trusted runbooks are code and need the same guardrails:
rate limits, safety interlocks, re-validation after every change. Status pages
must live outside the system they monitor", closing with "an
incident-communication single point of failure compounds every other failure."
AWS's own remediation, quoted in §3, is the rule implemented after the fact.

**The frontier.** Ch. 17's FC1 owns the copies, Ch. 18's FC2 owns
distribution's own modes, and this chapter's FC3 and FC4 own the procedure
layer; Ch. 20 closes the taxonomy with the rows that are about what gets said
and chosen, not what gets run.

## 6. Spec state and what the chapter hands forward

**Spec state.** BOOK-PLAN's row 19 schedules "F07, F08" with patterns "FC3,
FC4"; the chapter map's line reads "Ch. 19 Process and verification failures"
followed by "F07, F08 (FC3, FC4)". Plan and map AGREE exactly, recorded per the convention
that has governed every such check since Chapter 6. The row's title in the
plan is "Process and verification failures"; this chapter's headline follows
it. The F08 teaser contract with Ch. 5 is honored: the diagnosis line was
quoted there, the full chain is here. No non-register sources were needed:
all three sources are register URLs, fetched byte-identical this session.

**Forward pointers.** Ch. 20 reads the wrong-choice and wrong-transition rows
(F09-F12), closing Part III's taxonomy with the communication class; Ch. 21's
driver census will count these rows' drivers, and F08's is the class's
cleanest entry, none, since nothing was wrong with the decision to migrate;
Ch. 22's playbook inherits four rungs from this Part's failures: restore
drills, partition drills, runbook guardrails, post-cutover profiling.

## Exercises

●○○ (read the evidence column). Both rows are FP. For each row, name what a
reader may assert from its class, and say what the press-carry adds and what
it may not. (Answer: FP rows carry the operator's own command, timeline, and
remediation, so both mechanics and lessons are first-party. The NPR carry adds
third-party cost context, the $150M estimate with its chain, WSJ, via Cyence,
but it may not redefine the mechanism: NPR's "typo" framing is shorthand for
AWS's "one of the inputs to the command was entered incorrectly", and the
chapter keeps the operator's record as the mechanism of truth.)

●●○ (apply FC4's rule). Using the post's own remediation sentence, say what
guardrail F07's tool lacked, and design the floor check that would have
refused the command. (Answer: the tool "allowed too much capacity to be
removed too quickly", so it lacked both a rate control and a capacity floor.
The interlock: before executing a removal, read the target subsystem's current
capacity, compute the post-removal level, and refuse the command, or require a
second approver, whenever the result would take any subsystem below its
minimum required capacity level, exactly the safeguard AWS added after the
incident.)

●●● (design the post-cutover suite). A team has migrated its billing
aggregation to a new engine. Hardware dashboards are green, but the team has
run no profiling on the new engine's internals. Draft the verification suite
FC3 requires, using F08's own record as the template. (Worked answer at the
survey's level of detail: profile the new engine's own execution paths, query
planner and lock behavior, with the engine's flame-graph tooling, not the
hardware counters that green-lit the old engine; assert on time-critical jobs'
latency trend, not just their completion; budget for the unprofiled layer,
which is where the survey says regressions land; and keep the migration
reversible, as Cloudflare did with its Merge-table coexistence, so the fix can
ship upstream while old and new run together.)

◆ (pattern diagnostic). A team's post-migration regression has hardware
dashboards green and time-critical jobs slowing. Which of this chapter's two
failure classes is it, and what would the wrong response be? (Answer: FC3, the
unprofiled layer, and it is distinguishable from FC4 by the trigger: FC4's
failure fires at a procedure's execution, a command, a runbook step, while
FC3's fires in steady state after a completed migration. The wrong response is
to tune the hardware counters or blame the workload; the right one is the new
engine's own forensics, which is where F08's mutex was hiding. The design-time
pattern row is FC4's sibling rule: the verification suite is itself code and
needs the same review as the runbook.)

## Sources

All URLs byte-copied from `corpus/REGISTER.md`:

- F07 AWS post-mortem (FP): https://aws.amazon.com/message/41926/
- F07 NPR report (PR): https://www.npr.org/sections/thetwo-way/2017/03/03/518322734/amazon-and-the-150-million-typo
- F08 Cloudflare engineering post (FP): https://blog.cloudflare.com/clickhouse-query-plan-contention/

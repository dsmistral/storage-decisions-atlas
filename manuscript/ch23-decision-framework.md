# Chapter 23: The decision framework

## 1. Context: the corpus, compressed

This is the book's last chapter. Part I read the ten database families by
their strongest documented uses. Part II read the moves between them. Part
III read the failures. Part IV read the corpus by cause: Chapter 21 counted
the why (five real drivers, technology downstream of them), and Chapter 22
counted the how (one playbook in five dialects, with its rungs). What remains
is the smallest chapter with the largest job: to compress what the corpus
actually supports into rules a team can act on, and to say, for each rule,
which cases earn it and which failures enforce it.

The survey distilled such a framework at gather time, in a seven-rule list
it labels "A decision framework, distilled from the cases", and the chapter
map schedules this chapter as "The decision framework (seven rules)". The
book's plan carries the same seven rules in its row 23, compressed to their
labels: "Seven rules: start boring; vertical first; natural tenant key;
consistency matched to money; ops cost first-class; re-check the market
before building; migrate reversibly". The plan's inputs cell reads "P-index
whole": the rules are not new claims. Each one is a reading of pattern rows
the previous twenty-two chapters already established, and this chapter's job
is to make that mapping explicit, rule by rule, with the corpus's own
sentences as the evidence.

One discipline note before the rules. The survey's framework section ends
where this chapter begins: its rules are labelled as distilled from the
cases, and the cases' public record is survivor-shaped. The rules below are
the corpus's rules, not laws of nature. Where the corpus shows a rule's
boundary, the boundary is stated with the case that marks it.

## 2. The seven rules, and what stands behind each

| Rule | Survey text (distilled) | Pattern rows | Faces and failures |
|---|---|---|---|
| 1. Start boring | "One Postgres/MySQL on good hardware, measured" | P17, P3 (boundary), P15 (contrast) | C02 Stack Overflow, C03 37signals, C39 (the bold system's boring core) |
| 2. Vertical first | "Split vertically before horizontally" | P6, P2, P18 (modern variant) | C01 GitHub, C04 Shopify |
| 3. Natural tenant key | "Find the natural tenant and make it the shard key" | P4, P5, P7, P13 | C01, C04, C05, C26; F10 |
| 4. Consistency matched to money | "Match the consistency requirement to the money" | P10, P11, P1 (boundary) | C36 Twitter, C27 Google, C28 OceanBase, C10 Dynamo |
| 5. Ops cost first-class | "Weigh ops cost as first-class" | P8, P16, P12 (the cheap case) | C05 Instagram, C02, C41; the driver census (Ch. 21) |
| 6. Re-check the market | "Re-check the market before building" | P9, P15, P14 (the enabler) | C26 Pinterest, C25 DoorDash, C27/C28 (the eras) |
| 7. Migrate reversibly | "Migrate with reversibility" | P20, P19, P14 | C39 Dropbox, C41, T07, T13/F09 NexusTrade |

Two readings of the table. First, the twenty pattern rows of the P-index all
sit in at least one rule's column: the framework is the whole index read in
decision order, not a new theory. Second, two rules carry a registered
failure in their face column, and they are the two steps teams skip most
often: the wrong tenant key (F10, rule 3) and the wrong transition
(T13/F09, rule 7). The other failures enforce the rules from outside the
table: the backup class (Chapter 17), the distribution class (Chapter 18),
and the process class (Chapter 19) are what happens after a rule-following
team migrates anyway, which is why Chapter 22's rungs are bolted onto rule 7
rather than into it.

## 3. The rules at the sources

**Rule 1: Start boring.** The survey's text is: "One Postgres/MySQL on good
hardware, measured." Its ceiling claim is the corpus's own surprise, split
here at the source's dash: "it is higher than almost everyone believes". The
register's strongest boring face is C02, whose operator states the
architecture in one line: "SQL Server as our single source of truth." The
pattern behind the rule is P17's, which states it from the other side:
"inside a bold architecture, choose the boring engine", whose registered face
is Magic Pocket's sharded-MySQL Block Index. The rule's boundary is P3's: a
managed primitive is a bridge, and Netflix's SimpleDB stop is the registered
face of boring-then-wrong at volume. And the survey's own recommendation
section makes the rule operational: "default to a converged engine
(Postgres/pgvector-class, MySQL/Vitess, or a distributed SQL product if
multi-region transactions are real requirements)".

**Rule 2: Vertical first.** The survey's rule: "Split vertically before
horizontally", with its warrant "GitHub's domain tables and Shopify's pods
are lower-risk and reversible; row-level sharding is neither". GitHub's own
post supplies the sequence and the guard: "Building on top of schema domains,
two new SQL linters enforce virtual boundaries between domains." The same
post states the endpoint honestly, vertical first and horizontal in addition:
"In addition to vertical partitioning to move database tables, we also use
horizontal partitioning (aka sharding)." The word "addition" is the rule:
horizontal sharding arrived after the domain splits had paid for years, which
is P6's registered reading of C01. The modern variant is P18's, Cloudflare's
Durable Objects: distribute the application and keep each database
single-writer, which is vertical-first thinking pushed to its logical end.

**Rule 3: Natural tenant key.** The survey's rule is the book's most
repeated lesson, and it is two rules deep, split here at the source's dash:
"Find the natural tenant and make it the shard key" and "and make tenants
movable (Shopify) rather than statically hashed". Its warning is the survey's
own: "Never choose the organizational boundary (Slack's workspace) when a
finer one exists." The corpus prices the warning. Slack's post states both
the endpoint and the cost of the wrong start: "Our migration to Vitess began
in 2017 and Vitess now serves 99% of our overall query load." But the same
post's hot-spot bullet records what the workspace key had been costing: "we
were hitting some major hotspots, while also massively underutilizing the
majority of our database fleet." F10 is that sentence's design-time cause,
the "original sin of early Slack infrastructure" this book has quoted since
Chapter 13, and the survey's three-year correction. P13 adds the planning
debt: a fixed split budget is deferred architecture with a due date, Dropbox
Edgestore's "only 2 more splits" being the registered face.

**Rule 4: Consistency matched to money.** The survey's rule: "Match the
consistency requirement to the money", with the test "Anything that bills,
debits, or uniquely identifies (Google, Alibaba, Twitter's retrofit) needs
strong consistency; caches, feeds and carts (Amazon) genuinely don't". The
registered face is Twitter's 2016 retrofit, whose own post states the stake
in one sentence: "If we can't guarantee uniqueness of, for example, email
addresses registered with Twitter accounts, one email address may get
attached to two accounts." The same post states the price side of the rule,
which is why the rule says matched rather than maximum: "As low latency and
strong consistency are trade-offs, many of our customers inside the company
prefer the flexibility to mix-and-match consistency types." P10's rule is
the corpus's hindsight: every team that gave up strong consistency for
availability bought it back later. P11 is the buyer's contract: accept higher
per-op latency rather than give up transactions. And P1 marks the boundary
case: where no money semantics exist, availability-first with app-side
reconciliation remains the disciplined choice, Dynamo's registered face.

**Rule 5: Ops cost first-class.** The survey's rule: "Weigh ops cost as
first-class", and its enforcement is the driver census of Chapter 21, where
ops burden and cost at scale carry seven of the census's twenty-one rows
between them. The register's C02 face is an operator saying the quiet part:
"CPU utilization on the database tier is something we like to keep very low,
but it's actually a little high at the moment due to some plan cache issues
we're addressing." That sentence is the rule's substance: the cost of a
database is paid in exactly this currency, attention, and the engine your
team can operate while paying it wins, per P8's "the engine your small team
can operate wins". The survey's recommendation section turns the rule into a
test: "require a written ops-cost forecast at 3× current scale (the
Twitter/Discord test), an open-source or platform plan (the Vitess/MyRocks
test), and an engine-agnostic abstraction layer (the Panda test)". P16's
fails-when guards the rule's inputs: cost is vendor-reported and unaudited,
verify before generalizing.

**Rule 6: Re-check the market before building.** The survey's rule: "Re-check
the market before building", with the chronology that proves it: "In 2012
Twitter had to build Manhattan; in 2026 Pinterest could evaluate ten products
and adopt one (TiDB)." This is the rule Chapter 14 demonstrated case by case,
and the register keeps its newest receipt current, per the InfoQ report:
"Pinterest says the
platform supports petabyte-scale data and thousands of pipelines, with online
changes typically available within 15 minutes to an hour." P9's rule states
the loop the re-check closes: "adopt → break → build simple → evaluate
honestly → buy the converged engine", with P9's fails-when naming the failure
that skips it, one bad era becoming permanent infrastructure. P15 is the
rule's other face: "the builds that paid off became platforms or open source;
the internal-only builds delivered less than the 2026 product". The rule's
boundary case is
P12's: when the pain is in the storage engine and the protocol can stay, the
engine swap is the third option between boring and building, and it is
usually the cheapest of the three.

**Rule 7: Migrate reversibly.** The survey's rule: "Migrate with
reversibility", followed by the playbook itself, which is Chapter 22's
subject, and the day-60 test this book has quoted since Chapter 20: "If your
plan cannot return to the old system on day 60, it is not a plan". The
survey's parenthetical is the compliance list: "Discord, MyRocks, Dropbox all
obeyed this". The newest first-party receipt in the register is DoorDash's:
the migration was staged so that each table extraction kept "ensuring easy
and lossless reversion in the event something went wrong", the Cockroach
Labs page's own wording, re-verified live at this chapter's authoring (the
page was a dead stub around Chapter 22's authoring; the drift is noted in
Chapter 22 §6). Rule 7 is the one that makes the other six
affordable: F09's NexusTrade survived a wrong choice, and T13's two-week
round trip is the smallest reversibility proof in the corpus, while F06
shows the same rule at zero: no out-of-domain backup, nothing to return to.

## 4. How the rules bind each other

The rules are not a checklist; they are an ordering, and the corpus shows
what each ordering error costs. Rule 4 outranks rule 1: the boring default
holds only until money semantics arrive, and Twitter's retrofit is what
buying consistency back afterwards looks like, so the money test runs before
the default is chosen, not after. Rule 3 guards rule 2: vertical splits buy
years, but only a natural, movable key makes the horizontal step safe when
it comes, and F10 is the proof that a coarse key survives the vertical stage
and detonates at the horizontal one. Rule 5 is the tiebreaker between rules
1 and 6: when boring is insufficient and building is tempting, the ops-cost
forecast and the engine swap are the two exits, and the survey's
recommendation bundles them with the abstraction layer as the three
build-tests. Rule 6 disciplines rule 1's complacency: the boring default is
re-chosen against the market each era, which is what Pinterest's 2022
evaluation was. Rule 7 binds all of them: rules 1 through 6 choose, and rule
7 lets a team un-choose, which is the property every surviving wrong choice
in this corpus shares.

Verdict (assessment). The framework's real finding is its order. The corpus's
failures are rarely failures of technique; they are rule-skips, and the skips
have a shape: technology chosen first (the driver census's downstream
fallacy), the money test run late or never, the key chosen at design time
and defended for years, the build justified by a benchmark instead of an ops
forecast, and the old path dismantled at cutover. A team that runs the rules
in order, boring default first, money test second, key third, ops cost as the
tiebreaker, market re-check each era, reversibility always, has the corpus's
whole failure catalogue working as a guardrail rather than as a surprise.
That is a judgement about the record this book has assembled, and it is
labelled an assessment because the corpus contains no controlled trial of
the framework, only twenty-one migrations that mostly obeyed it and twelve
failures that mostly did not.

## 5. The pattern index, whole

The plan's inputs cell for this chapter reads "P-index whole", and the
reading is literal: the framework's rule columns in §2 cover all twenty
pattern rows. P1, P10 and P11 are rule 4's consistency cluster, with P1 as
its boundary. P2, P6 and P18 are rule 2's shape cluster. P4, P5, P7 and P13
are rule 3's key cluster. P8, P16 and P12 are rule 5's cost cluster, P12
doubled into rule 6 as the third option. P9, P15 and P14 are rule 6's market
cluster, P14 doubled into rule 7 as the abstraction that keeps engines
replaceable and rollbacks buildable. P17 is rule 1's core, with P3 as its
boundary and P15 as its contrast, the last doubled in from rule 6's cluster.
P19 and P20 are
rule 7's method and guard. No pattern row is unused, and no rule rests on
fewer than two rows, which is the book's structural argument that the
framework is the corpus's and not the author's.

The five failure classes are the framework's negative space. FC1, the backup
class, is rule 7's precondition: a warm rollback presumes a copy that
restores, and Chapter 17's four failures are rule 7 run with an old path
that did not work. FC2, the distribution class, is rule 3's cost side:
adopting distribution means adopting its failure model, per Chapter 18. FC3
and FC4, the process classes, are rule 5's unlisted line items: profiling
and runbook maintenance are ops cost, per Chapter 19. FC5 is rule 6's
sibling: "purpose-built" is marketing until measured on your queries,
NexusTrade's lesson, per Chapter 20. The driver census closes the frame: the
five real drivers of Chapter 21 are the inputs the rules consume, and
technology is downstream of all of them.

## 6. Spec state and the hand-off to the appendices

BOOK-PLAN's row 23 titles this chapter "The decision framework" and carries
the seven rules compressed to labels; the chapter map's line, "The decision
framework (seven rules)", agrees, and this chapter quotes the survey's full
rule texts as the governing wording, split at their dashes where the survey's
punctuation requires it (rules 1 and 3). The plan's inputs cell reads
"P-index whole", and §5 reads it literally; the Part IV table has no Patterns
column, consistent with rows 21 and 22. One spec-state divergence is
recorded per the book's convention: the plan's appendix rows still carry
their pre-R6 scope, appendix A stopping at C47 and T20, appendix C at five
deferrals and three watch-lists, while the corpus and its register have stood
at C01-C66, T01-T30, F01-F12, D1-D8 and W1-W5 since round 6; the appendices
follow the corpus, and the stale cells are flagged here rather than silently
obeyed. The appendices then carry the register, the methodology and evidence
ladder, and the open questions, deferrals and watch-lists; they are the
book's final unit, and this chapter is its last argument. The diagnostic
below is the book's last exercise.

## Exercises

●○○ (read the rule table). For each of GitHub, Twitter's 2016 retrofit and
NexusTrade, name the rule its registered evidence earns, and the failure
class that enforces it. (Answer: GitHub earns rule 2 and rule 3 together,
with F10 as rule 3's failure face; Twitter's retrofit earns rule 4, with P10
as its pattern and the uniqueness stake as the test; NexusTrade earns rule 7
and rule 6's boundary, its round trip possible only because the old path was
kept intact, its wrong choice priced by FC5's measure-on-your-queries rule.)

●●○ (apply the framework). A twenty-engineer team runs a profitable
marketplace: billing in the primary database, a feed, and a search feature
that has outgrown its index. Apply the seven rules in order and say which
two bind first. (Answer: rule 4 binds first, the billing path needs strong
consistency and is not a candidate for an availability-first store; rule 5
binds second, twenty engineers sits inside P8's territory, so the search
feature wants a
managed or embedded engine rather than a built one; rule 1 defaults the rest
to boring, rule 2 splits any growth vertically first, rule 3 picks the order
or shop boundary if sharding comes, rule 6 re-checks the search market
before anything is built, and rule 7 shapes whichever move is made.)

●●● (critique). The framework's rules come from a survivor-shaped record:
the failures that blogged are the ones that survived to blog. Which rule is
most endangered by that bias, and which corpus row is the best evidence
against the objection? (Answer: rule 7, because the record overstates how
often reversibility existed; the best counter-evidence is T13/F09, a
published failure whose round trip was only possible because the old path
was intact, plus F06's Code Spaces, a failure published by a third party
precisely because the company did not survive, which is the record
admitting its own survivorship at the worst case.)

◆ (diagnostic). Take the system you work on and run the seven rules in
order, writing one sentence per rule. If rule 4's money test changes rule
1's default, you have found the framework working; if rule 7's day-60 answer
is nothing, you have found the book's whole argument in your own stack.

## Sources

The chapter's factual base is the register (`corpus/REGISTER.md`), the survey
(`corpus/SURVEY.md`), ANALYSIS (`corpus/ANALYSIS.md`) and the P-index
(`PROJECT.md`), verified across sessions 1-47; the six direct-quote pages
were re-fetched and verified verbatim from the live pages in this session:

- Stack Overflow (C02): https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/
- GitHub (C01): https://github.blog/engineering/infrastructure/partitioning-githubs-relational-databases-scale/
- Slack (C01-adjacent): https://slack.engineering/scaling-datastores-at-slack-with-vitess/
- Twitter (C36): https://blog.x.com/engineering/en_us/a/2016/strong-consistency-in-manhattan
- Pinterest (C26): https://infoq.com/news/2026/10/pinterest-event-time-partition/
- DoorDash (C25/T03): https://www.cockroachlabs.com/blog/aurora-postgres-to-cockroachdb/

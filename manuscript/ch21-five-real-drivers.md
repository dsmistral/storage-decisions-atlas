# Chapter 21: The five real drivers

## 1. Context: Part IV reads the whole register

Parts I through III read the corpus by shape: ten database families, thirty
transitions, twelve failures. Part IV reads it by cause, and this chapter runs
the census the book has been promising since Ch. 19's forward pin. The survey's
first principle is the chapter's thesis: "Nobody migrates for technology's
sake." Its continuation names the census's categories: "Behind nearly every one
of the 20 cases sits one of five real drivers: availability requirements,
operational burden, cost at scale, transactional guarantees, or team skill.
Technology choice is downstream of these."
([corpus/SURVEY.md](#sources), principle 1).

The corpus states the five under two namings, and both belong in the record.
The survey's cross-case section titles them "Availability and blast radius",
"Operational burden", "Cost at scale", "Correctness requirements", and "Team
skill"; the survey's own principle 1 calls the fourth "transactional
guarantees"; ANALYSIS's driver synthesis and BOOK-PLAN's row 21 use
"correctness requirements". The plan's row 21 names the idea and its direction
in one line: "Availability/blast radius, ops burden, cost at scale,
correctness requirements, team skill", followed by the punchline "technology
is downstream of these". The chapter keeps the survey's section titles and
notes the synonymy once, here.

## 2. The census: twenty-one cases, five drivers

The census backbone is the survey's "How to read these cases" table, whose
Primary driver column assigns driver words to all twenty-one rows (twenty
survey cases plus Cloudflare's Durable Objects row, "The 2026 generation of
the same trade"). Reading each row's driver words into the five categories:

| Driver | Survey-table rows (the table's own driver words) | n |
|---|---|---|
| Availability and blast radius | Amazon cart ("availability under partition"), Netflix ("availability, cloud"), GitHub ("blast radius, growth"), Shopify ("merchant tenancy") | 4 |
| Operational burden | Twitter ("ops burden, latency, consistency"), Pinterest ("NoSQL broke; then HBase ops"), Discord ("GC pain, hot partitions, cost"), Dropbox metadata ("sharding ceiling") | 4 |
| Cost at scale | Amazon consumer ("cost, agility, license"), Dropbox files ("cost at exabyte scale"), Facebook ("space on flash") | 3 |
| Correctness requirements | Slack ("sharding-key fix, resharding"), Google ("transactions + global scale"), Alibaba ("consistency, peak, cost"), Cloudflare DO ("strong consistency at edge") | 4 |
| Team skill | Instagram ("growth with 3 engineers"), Uber ("ops skill, write patterns"), Stack Overflow ("simplicity"), 37signals ("team size, speed") | 4 |
| Residual or mixed | YouTube ("write scale"), LinkedIn ("scale + features + cost") | 2 |

Three mapping judgments are recorded, not hidden. Alibaba is a dual: the
survey's own five-driver narrative lists it under both correctness and cost,
and ANALYSIS's faces do the same (C28 sits in both cells). LinkedIn's cell is
mixed, with cost as its only five-driver strand (ANALYSIS's cost face C46 is
Amazon's Oracle exit, not LinkedIn; LinkedIn appears in no ANALYSIS driver
cell). YouTube's "write scale" is the one driver-word the five categories do
not name: growth. The survey's five-driver narrative leaves YouTube out of its
company lists entirely, and the census records that as a finding rather than
forcing the row. Every other row maps cleanly, and the mapping agrees with
ANALYSIS's face cells: availability (C10, C15, C04, C01), ops burden (C36,
C38, C26, C40), cost at scale (C41, C39, C46, C28), correctness (C27, C28,
C36, F10-adjacent), team skill (C05, C37, C02, C03).

## 3. The drivers, one by one

### Availability and blast radius

The survey's reading: "the fear is not QPS but one failure taking everything.
The structural answer is almost always tenant or domain isolation, not a
different database." The register's faces carry the numbers: C10, Amazon's
Dynamo, "Cart/sessions always-writable; app-side conflict resolution"; C15,
Netflix, "10,000+ instances, 6 PB, >1T requests/day; Oracle→SimpleDB→Cassandra
after 2008 3-day outage"; C04, Shopify, "MySQL sharded by shop_id since ~2014;
pods isolate MySQL+Redis+Memcached"; C01, GitHub, "1,200+ MySQL hosts, 300+
TB, 5.5M QPS, 50+ clusters; vertical partition first". The live voice for the
whole class is Cockcroft's, verified fresh this session: "We had a single data
center, which meant we had a single point of failure", with the repair's shape
in "They tend to break at different times, so you're losing small pieces of
the system, rather than the whole system at once." Ch. 20 read the same
sentences as F12's architecture lesson; here they are the driver that the
failure taught.

### Operational burden

The survey's reading: "every \"we adopted the hot new store\" story eventually
became a story about GC pauses, repairs, hot partitions, babysitting nodes,
and on-call load." Twitter's own words, fetched fresh this session: "We were
spending far too much time firefighting production systems to meet the
performance expectations of our various products, and standing up new storage
capacity for a use case involved too much manual work and process. Our
experience developing and operating production storage at Twitter's scale made
it clear that the situation was simply not sustainable." Discord's chronicle,
also fresh: "GC pauses affecting latency, all the way to super long consecutive
GC pauses that got so bad that an operator would have to manually reboot and
babysit the node in question back to health. These issues were a huge source
of on-call toil, and the root of many stability issues within our messages
cluster." Two engines, one story, as the survey says; and Ch. 20's F10 is the
class's design-side cousin, where the burden arrived as hotspots from a key
chosen years earlier.

### Cost at scale

The survey's reading: "Cost, not fashion, drives the largest migrations." The
register's faces: C41, Facebook's MyRocks, where the space saving is the
registered headline; C39, Dropbox's Magic Pocket, "cost at exabyte scale" per
the survey table; C46, Amazon's consumer Oracle exit, where the survey's
honesty note applies, "the license renewal was due" (a real driver in the
Amazon and Alibaba Oracle exits, visible between the lines); C28, OceanBase,
the survey's "consistency, peak, cost" triple. The freshest voice in the
class is Dropbox's, on what the built system's substrate became: "MySQL turned
out to be more than capable", and the Block Index is "a giant sharded MySQL
cluster; this turned out to be a really great decision in terms of
simplifying development and minimizing unknowns." The cost driver bought the
exabyte system, and the boring choice inside it is part of why the bill stayed
payable.

### Correctness requirements

The survey's reading is the class's sharpest sentence: "billing, ledgers,
identity and uniqueness eventually force strong consistency. Every team that
gave it up for availability bought it back later, expensively." The faces:
C27, Google's F1 on Spanner for AdWords; C28, OceanBase; C36, Twitter's
Manhattan retrofit, the same company that had given consistency up coming back
for it; Slack, ANALYSIS's "F10-adjacent" face, where the correctness debt rode
in on the tenant key. Cloudflare's Durable Objects row, "strong consistency at
edge", is the survey's 2026-generation entry. Ch. 19's F08 belongs in this
class's orbit too: the workload that broke was billing aggregation, the
survey's own first correctness word.

### Team skill

The survey's reading: "the engine your best operators know is worth more than
any benchmark. Uber is the cautionary twin: skill justified the move, but its
blog blamed the engine, misleading readers for years." The faces: C05,
Instagram, "growth with 3 engineers" per the survey table and "3 engineers" in
the register row; C02 and C03, the staying counter-examples, Stack Overflow's
"simplicity" and 37signals' "team size, speed"; C37, Uber, where the skill was
real and the published story was not, per Ch. 20's F11 reading and ANALYSIS's
P8 row. Yelp's T23, the honest mirror, said the quiet part plainly, and the
register's F11 row records what happens when a team does not.

## 4. What the census shows: technology is downstream

Read together, the twenty-one rows make the survey's regularities visible.
First, the tenant key: "Shopify (shop), Slack (channel, after workspace
failed), Instagram (user ID in the ID itself), Cloudflare (object)", with the
survey's warning "Choose it early and choose it fine-grained." Second, the
shape: "Every successful migration had the same shape: dual writes → backfill
→ shadow reads with diffing → incremental cutover (per tenant/shard) →
rollback kept warm throughout." Third, the builds: "Build only what converges.
The builds that paid off (Vitess, MyRocks, Magic Pocket) became platforms or
open source", "the externality was part of the return", while "The builds that
merely solved an internal need (Espresso, Manhattan, Schemaless) delivered
less than the equivalent 2026 product would, because their teams bear the full
maintenance forever." The class's verdict (assessment): the census's five drivers
predict the corpus's behavior better than any engine-generation timeline;
availability buys isolation, burden buys managed services or boring engines,
cost buys builds only at the top of the scale, correctness buys back what
availability sold, and skill decides what the team can actually operate. The
rhetoric-vs-reality gap is the census's honesty note: "we needed five nines"
is often the other four drivers wearing availability's clothes, and the
survey's two receipts (Twitter's firefighting sentence, the license renewals)
are the chapter's proof that reading driver words literally is a mistake.

## 5. The failure rows' drivers

The census's negative faces are the Part III rows, and Ch. 20's §6 pins carry
directly. F08 is the census's cleanest entry, none: nothing was wrong with
Cloudflare's decision to migrate, the driver was sound, and the failure lived
in the verification layer (Ch. 19's FC3). F09's return is priced by the
register row's last cell, the cost the "purpose-built" premise ignored. F10's
correction driver is the design key itself, per the register row and the
survey's dossier 5 motivation. F12's move is availability after the SPOF, the
register row's "triggered the cloud migration". F11 is not a driver at all but
a driver's failure of communication: the skill justification was real, the
published mechanics were not, which is why the census files it under none of
the five and under wrong communication instead. And the survey's cross-failure
line gives the failures their common driver-shaped lesson: "Wrong transitions
are survivable only with reversibility preserved", with Dropbox's own
reversibility sentence, "for the initial migration out of S3 to Magic Pocket,
we built the ability to move data back and forth", carried at survey level
where the register's DCD-cited record preserves it.

## 6. Spec state and what the chapter hands forward

**Spec state.** BOOK-PLAN's row 21 titles the chapter "The five real drivers"
and the chapter map's line reads "Ch. 21 The five real drivers (cross-case
analysis)": the title AGREEs exactly; the map adds the annotation, the plan's
idea cell names the five and their direction, and the plan's pattern cell is
empty, which for a synthesis row is a recorded shape, not a gap, per the
empty-cells convention Ch. 11 established. The plan's inputs cell, "All
drivers across corpus", is what §2's census executes. Sources: the chapter's
evidence is the register, SURVEY, and ANALYSIS rows verified across sessions
1-43, plus four live pages re-fetched fresh this session (Twitter Manhattan,
Discord trillions, Dropbox Magic Pocket, InfoWorld Netflix) for the direct
driver quotes; no non-register sources were needed.

**Forward pointers.** Ch. 22's playbook is built on P19 and P20, and the
census's second regularity, "Every successful migration had the same shape",
is the playbook's spine in five dialects. Ch. 23's decision framework
distills the seven rules the survey already drafts, and the census's driver
table is the framework's evidence base. The appendices then carry the register
the census counted.

## Exercises

●○○ (read the census table). The survey table's Primary driver column uses
each row's own words, and §2 maps them into five categories. Name the two rows
the census does not force into the five, and say why. (Answer: YouTube, whose
"write scale" is the growth word the five categories do not name, and
LinkedIn, whose "scale + features + cost" is mixed, with cost as its only
five-driver strand; the survey's own five-driver narrative leaves YouTube out
of its company lists, and the census records both rows as residuals rather
than forcing them.)

●●○ (apply the census). A team tells you they need to move off Postgres
because the team needs five nines. Using the census's honesty note, name the two
receipts that show how often this rhetoric hides another driver, and say what
question you would ask next. (Answer: Twitter's own firefighting sentence,
where the availability story is an on-call-burden story, and the license
renewal the survey reports "visible between the lines" in the Amazon and
Alibaba Oracle exits; the next question is what actually hurt, an outage, an
on-call load number, a renewal date, or a bill.)

●●● (classify a driver stack). Take this chapter's five drivers and assign
each its strongest registered face from ANALYSIS's cells, then say which face
the census's failure rows invert. (Worked answer: availability, C10 with C15,
C04, C01; ops burden, C36 with C38, C26, C40; cost, C41 with C39, C46, C28;
correctness, C27 with C28, C36, F10-adjacent; skill, C05 with C37, C02, C03.
The failure rows invert the drivers' complacent forms: F08's none shows a
sound driver can still fail in verification, F09 shows cost inverted by an
unmeasured premise, F10 shows availability-through-isolation inverted by a
coarse key, F12 shows the driver arriving only after the outage, and F11 shows
skill inverted by its own press release.)

◆ (pattern diagnostic). A migration post leads with a benchmark win and
mentions the team's on-call rotation only in passing. Which driver does the
census predict is real, and what would the register's honest-mirror pattern
look like? (Answer: operational burden is the likely real driver, on the
survey's reading that "every \"we adopted the hot new store\" story eventually
became a story about GC pauses, repairs, hot partitions, babysitting nodes,
and on-call load"; the honest mirror is Yelp's T23, which said the skill-and-
standardization reason plainly, per the register row's "the honest mirror of
T11/F11". The wrong response is to compare benchmarks; the right one is to ask
who carries the pager.)

## Sources

The chapter's factual base is the register (`corpus/REGISTER.md`), the survey
(`corpus/SURVEY.md`), and ANALYSIS (`corpus/ANALYSIS.md`), verified across
sessions 1-43; the four direct-quote pages were re-fetched and verified
verbatim from the live pages in this session:

- Twitter Manhattan (C36): https://blog.x.com/engineering/en_us/a/2014/manhattan-our-real-time-multi-tenant-distributed-database-for-twitter-scale
- Discord trillions of messages (C38): https://discord.com/blog/how-discord-stores-trillions-of-messages
- Dropbox Magic Pocket (C39): https://dropbox.tech/infrastructure/inside-the-magic-pocket
- InfoWorld Netflix (C15/F12): https://www.infoworld.com/article/2171162/big-movies-big-data-netflix-embraces-nosql-in-the-cloud.html

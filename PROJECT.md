# PROJECT.md — Storage Decisions Atlas project record

## Current state (updated each session)

**Phase: 1 → 2 (Phase 1 scope gate PASSED 2026-10-20/21; R5 freshness pass DONE; R6
verification pass DONE; chapter authoring may begin).** The survey corpus is complete
through six research rounds (R1–R6): 66 cases (C01–C66), 30 documented transitions
(T01–T30), and 12 failure post-mortems (F01–F12), all register-first with exact source
URLs. The readable master survey lives at `corpus/SURVEY.md`; R5/R6 findings live in the
register and analysis (fold into the survey at authoring time if needed).

**Scope approval (user gate, session 1):** the 4-part / 23-chapter structure
(10 family chapters with 2–4 compared cases each, 6 transition chapters, 4
failure chapters, 3 synthesis chapters, plus appendices A/B/C) is APPROVED as
planned, with **primary audience: working engineers / architects** — favor
technical depth (access patterns, operational detail, failure mechanics) over
executive framing; decision guidance addresses the engineer who runs the system.

**Chapter 1 AUTHORED + REVIEWED (sessions 4–5, 2026-11-25):** manuscript master
`manuscript/ch01-relational.md` (markdown canvas rendered for reading); scope per
BOOK-PLAN spec; inputs C01, C02, C03, C47, C37 + R6 counter-weights C56, C61,
whose SURVEY dossiers (22a/22b) were folded in with 7 new source-notes rows.
Review passed session 5 with 3 findings fixed (receipts in row 5) and a
planning gap logged (to-do 5).
**Chapter 2 AUTHORED + AUTHOR-CHECKED (session 6) and REVIEWED (session 7):**
manuscript master `manuscript/ch02-document.md` ("Document: three reasons, one
aggregate"; C06, C07, C08, C09 + T10/T19 preview; patterns P2/P15). Review
passed session 7 with 4 objections resolved (receipts in row 7).
**Chapter 3 AUTHORED + REVIEWED (sessions 8-9, 2026-11-25):** manuscript master
`manuscript/ch03-key-value.md` ("Key-value: one pattern, three scales"; C10
design origin, C11, C12, C13 at giant/product/small scale; patterns P1/P2/P16).
Review passed session 9 with 4 objections fixed (receipts in row 9).
**Chapter 4 AUTHORED + AUTHOR-CHECKED (session 10, 2026-11-25):** manuscript master
`manuscript/ch04-wide-column.md` ("Wide-column: three fleets and the JVM cure";
C14 Apple planetary fleet, C15 Netflix transitional stop, C16 Instagram
Rocksandra transplant, C38 Discord full-treatment exit, C36 Manhattan companion;
patterns P3/P9/P12; cure-ladder comparison; graded exercises + ◆ diagnostic).
Battery green (5/5 register IDs incl. C14/C15/C16/C36/C38, 10/10 exact URLs in
register, 6 `## N.` sections, markers each =1, zero em-dash, zero placeholders);
live probes verified Discord quotes verbatim, DevPro fleet credits, InfoWorld
Netflix quotes; New Stack fetch truncated at the 32,793-char cap, corroborated
via search snippets. Quote-hygiene fix at authoring: "proved unreliable at their
volumes" was a survey paraphrase, quote marks removed. Watch D1 (Apple
FoundationDB press-only). Phase 3 review passed session 11 with 4 objections
fixed (receipts in row 11). Next unit: Ch. 5 (Columnar: fan-in and fan-out;
C17 Cloudflare, C18 Bloomberg, C19 CERN LHCb on ClickHouse; T05, T06;
P2 + FC3 preview (F08)).
**Chapter 5 AUTHORED + AUTHOR-CHECKED (session 12, 2026-11-25):** manuscript master
`manuscript/ch05-columnar.md` ("Columnar: fan-in and fan-out"; C17 Cloudflare
fan-in as the T05/T06 pair (P2's disciplined face), C18 Bloomberg fan-out (VP,
ZooKeeper stress→Keeper, DR drills), C19 CERN LHCb science breadth-line (PR),
F08 opened as the FC3 teaser, full read Ch. 19; comparison table fan-in vs
fan-out vs science; graded exercises + ◆ diagnostic). Battery green (8/8
register/transition/failure IDs, 6/6 exact URLs register-copied, markers each
=1, zero em-dash, zero placeholders). Live probes: CF HTTP analytics and CF
logs posts verbatim (6M logs/s, "much smaller", "reduced by eight times"),
Wikipedia C19 verbatim, F08 "massive lock contention" verbatim; CF billing
post live-hit; ClickHouse-hosted pages (C17-VP, C18) fetch as ~471-char
shells, corroborated via search snippets (Bloomberg "hundred million securities
all at once" verbatim; Cloudflare quadrillion-event scale via news coverage).
Also this session: session-11's O2 was itself corrected, the Discord blog does
carry "we need to migrate trillions of messages with no downtime" verbatim
(earlier probe context truncation hid it); the Ch. 4 C38 bullet now quotes the
requirement as stated (ch04 commit f648106); register T07 "no downtime" stands
supported (no emendation needed). Next unit: Phase 3 review of Ch. 5, then
Ch. 6 (Graph: three jobs; C20, C21, C22).
**Chapter 5 REVIEWED (session 13, 2026-11-25):** review passed with 5
objections fixed plus a consistency patch (receipts in row 13). Next unit:
Ch. 6 (Graph: three jobs; C20 ICIJ Panama Papers, C21 Zurich Insurance,
C22 eBay ShopBot), then its review.
**Chapter 6 AUTHORED + AUTHOR-CHECKED (session 14, 2026-11-25):** manuscript
master `manuscript/ch06-graph.md` ("Graph: three jobs"; C20 ICIJ exploration,
C21 Zurich acceleration, C22 eBay ShopBot inference; maturity ladder,
family rule + P15 contrast, BOOK-PLAN P2 cell flagged; graded exercises +
◆ diagnostic). Battery green (5/5 register IDs, 4/4 exact URLs in register,
10/10 quote targets, markers each =1, zero em-dash, zero placeholders). Live
probes: Neo4j ICIJ, Zurich PDF, eBay interviews verbatim; Computer Weekly
page dead-fetch, corroborated via search snippets. Next unit: Phase 3 review
of Ch. 6, then Ch. 7 (Time-series: the family both giants built; C23, C24
(+ F09 counter-case, T17), P15, FC5).
**Chapter 6 REVIEWED (session 15, 2026-11-25):** review passed with 5
objections fixed (receipts in row 15). Next unit: Ch. 7 (Time-series: the
family both giants built; C23, C24, F09, T17; P15, FC5), then its review.
**Chapter 7 AUTHORED + AUTHOR-CHECKED (session 16, 2026-11-25):** manuscript
master `manuscript/ch07-time-series.md` ("Time-series: the family both giants
built"; C23 Uber M3, C24 Netflix Atlas, F09 NexusTrade counter-case, T17 two
mountains; patterns P15 + FC5; build-vs-buy two-directions comparison; graded
exercises + ◆ diagnostic). Battery green (6/6 IDs, 6/6 exact URLs
register-copied, 12/12 verbatim targets, markers each =1, zero em-dash, zero
placeholders). Live probes: Uber billion + M3 posts verbatim, Atlas docs
Epic passage verbatim, NexusTrade post verbatim; Netflix TechBlog URLs are
Medium shells, quotes corroborated via indexed excerpts noted in-chapter.
Next unit: Phase 3 review of Ch. 7, then Ch. 8 (NewSQL: three triggers, one
destination; C25, C26, C27, C28; T03, T04; P9, P11, P15), then its review.
**Chapter 7 REVIEWED (session 17, 2026-11-25):** review passed with 4 fixes
(the 6.6B figure quoted verbatim from the press carry; the alerting quotes
restored to verbatim segments; the T17 DAG detail re-attributed to the
survey's characterization; the Ch. 22 pin corrected). Receipts in row 17.
Next unit: Ch. 8 (NewSQL: three triggers, one destination; C25, C26, C27,
C28; T03, T04; P9, P11, P15), then its review.
**Chapter 8 AUTHORED + AUTHOR-CHECKED (session 18, 2026-11-25):** manuscript
master `manuscript/ch08-newsql.md` ("NewSQL: three triggers, one
destination"; era-shaped: C27 Google 2012 build, C28 Alibaba 2013-19 build,
C25 DoorDash + C26 Pinterest 2022-23 buys; T03/T04; patterns P9, P11, P15;
three-triggers comparison; graded exercises + ◆ diagnostic). Battery green
(12/12 exact URLs register-copied, 28/28 quote targets
whitespace-normalized-verified, markers each =1, zero em-dash/placeholders).
Live probes: Google Cloud blog, dbdb.io, Alibaba Cloud case study, DoorDash
post, InfoQ 2026 verbatim live; The New Stack = cookie boilerplate before
text under the fetch cap, quotes via indexed excerpts noted in-chapter;
Pinterest Medium pages block fetches, quotes via indexed excerpts. Next
unit: Phase 3 review of Ch. 8, then Ch. 9 (In-memory: C29, C30, C31 + C57/C60
Aerospike, R6).
**Chapter 8 REVIEWED (session 19, 2026-11-25):** review passed with 3 fixes
(the Demirbas channel label; the Spanner-product convergence claim
downgraded to assessment with OceanBase as the register-sourced face; the
~10% per-query assessment pinned to SURVEY dossier 11). Receipts in row 19.
Next unit: Ch. 9 (In-memory: memcached plus your ops wrapper; C29, C30, C31
+ C57/C60 Aerospike at Indian scale, on-prem, R6), then its review.
**Chapter 9 AUTHORED + AUTHOR-CHECKED (session 20, 2026-11-25):** manuscript
master `manuscript/ch09-in-memory.md` ("In-memory: memcached plus your ops
wrapper"; C29 EVCache, C30 Facebook Memcache, C31 Twemcache + the R6
extension C57 PhonePe and C60 Flipkart on Aerospike, on-prem; the
correctness-owner split as the chapter's spine; patterns P1, P8 + P16
caution per ANALYSIS; T26 preview; graded exercises + ◆ diagnostic).
Battery green (8/8 exact URLs register-copied, 32/32 quote targets
whitespace-normalized-verified, markers each =1, zero em-dash/placeholders).
Live probes: EVCache wiki, NSDI'13 abstract, Twemcache post, PhonePe
customer story + fraud-model post, Flipkart blog + press release all
verbatim; BigDATAwire dead-fetch noted in-chapter. No SURVEY fold needed
for the R6 cases (register rows + ANALYSIS line 67 carried them; quotes
verified at the sources). Next unit: Phase 3 review of Ch. 9, then Ch. 10
(Vector: where the index lives; C32, C33, C34, C35; T14, T18, T20; P16, W1,
per BOOK-PLAN).

**Chapter 9 REVIEWED (session 21, 2026-11-25/26; close redone after the
session's first close pushes did not land):** review passed with 7 findings
fixed (receipts in row 21), headlined by the C30 contract-quote
re-attribution (the conference page's Public Summary by Michael Piatek, not
the authors' abstract) and the EVCache zone-claim rewrite; the
fraud-complaints quote restored to full verbatim. Chapter status: REVIEWED.
Next unit: Ch. 10 (Vector: where the index lives; C32, C33, C34, C35; T14,
T18, T20; P16, W1, per BOOK-PLAN), opened in row 22; then its review.

**Chapter 10 AUTHORED + AUTHOR-CHECKED (session 22, 2026-11-26):** manuscript
master `manuscript/ch10-vector.md` ("Vector: where the index lives"; the
placement axis — dedicated engine (C32 turbopuffer), library (C33 Spotify
Annoy→Voyager), embedded index (C34 Confident AI Pinecone→pgvector) — with
the incumbent's counter-flow (C35 Pinecone, users arriving after pgvector)
documenting the unwind in both directions per T14/T18/T20; ANALYSIS
records no pattern rows for C32-C35, so §6 uses the Ch. 6 convention
(placement-axis family rule, P16's caution side, W1 watch held open);
graded exercises + ◆ diagnostic). Battery green (9/9 exact URLs
register-copied, 30/30 quote targets — 25 verbatim, 5 words-verbatim
modulo the sources' markdown bold markup, noted; markers each =1, zero
em-dash/placeholders). All 9 register sources fetched live; Latent Space
at the fetch cap and corroborated in-chapter. Next unit: Phase 3 review
of Ch. 10, then Ch. 11 (The transition matrix: T01-T30 survey).

**Chapter 10 REVIEWED (session 23, 2026-11-26):** review passed with 2
findings fixed (the C33 ceilings parenthetical resourced onto the post's
verbatim in-memory framing, dropping an unsupported filtering-absence
claim; the four-trillion-document precision fix) plus one records
correction (row 22's unverifiable "Jul 2026" date for C34 dropped).
Battery: 28/28 quote targets verbatim (4 modulo curly-apostrophe
variants), 9/9 URLs register-copied, markers each =1, 6 numbered
sections, zero em-dash/placeholders. Chapter status: REVIEWED.
Next unit: Ch. 11 (The transition matrix: T01-T30 survey, per BOOK-PLAN;
Part II opens), then its review.

**Chapter 11 AUTHORED + AUTHOR-CHECKED (session 24, 2026-11-26):** manuscript
master `manuscript/ch11-transition-matrix.md` ("The transition matrix: how to
read it"; a survey chapter over T01-T30: what a T-row is, the matrix grouped
by destination, the dense cells with live-verified verbatim anchors, the
empty cells as recorded findings (survivor bias, D3/D5/D6/D8), P19 + P20 as
the reading lenses, spec state flagged, forward pins to Chapters 12-16 and
watch states W1/W2/W5). Spec note: BOOK-PLAN's "T01-T20" spec cell is stale
(pre-R6); the chapter map's "T01-T30 survey" governs and the chapter flags
it per the Ch. 6 convention. Battery: 30/30 T-IDs cited, 7/7 exact URLs
register-copied, 8 source-level quotes live-verified verbatim, corpus-quote
fragments byte-verified against STATE/REGISTER/P-index, markers each =1, 6
numbered sections, zero em-dash/placeholders. Next unit: Phase 3 review of
Ch. 11, then Ch. 12 (Relational exits).

**Chapter 11 REVIEWED (session 25, 2026-11-26):** review passed with 3
findings fixed (the R5/R6 addition count in the columnar-inflow paragraph
corrected to four of six per the STATE round ledger; the T28 movers cell
realigned, "Uber + Zerodha"; the W2 gloss rewritten: Pinterest's
HBase→TiDB is not the inverse of T25, the TiDB-exit side is documented by
no one but Zomato). Clean: matrix censuses (30/30 T-IDs, 9 relational-
origin, 6 columnar-destination), the Zerodha two-figures caution, all
corpus-quote fragments, all BOOK-PLAN forward pins, the P14-backed
bidirectional-S3 wording. Battery: markers each =1, 6 numbered sections,
zero em-dash/placeholders, 7/7 URLs register-copied, parity exact.
Chapter status: REVIEWED. Next unit: Ch. 12 (Relational exits; T01, T02;
C15, C36, C46; P1, P2, P3, P10, per BOOK-PLAN), then its review.

**Chapter 12 AUTHORED + AUTHOR-CHECKED (session 26, 2026-11-26):** manuscript
master `manuscript/ch12-relational-exits.md` ("Relational exits: right for
their time"; the three pioneering programs read whole: C15 Netflix
Oracle→SimpleDB stop→Cassandra, C36 Twitter MySQL→Cassandra→Manhattan,
C46 Amazon's 7,500-database/75 PB exit split by workload to DynamoDB/Aurora/
RDS/Redshift; the exits, the figures with 13 live-verified verbatim spans,
and the afterlives as the chapter's spine; patterns P2 (C46 face + savepoint
bill), P3 (C15 face), P10 (C36 retrofit face), P1 (discipline reading);
graded exercises + ◆ diagnostic). Battery: 13/13 source spans verbatim,
5/5 corpus fragments byte-verified, markers each =1, 6 numbered sections,
zero em-dash/placeholders, 5/5 URLs register-copied. One garbled sentence
caught in the first push's fetch-back and repaired (83ef72a0). Chapter
status: AUTHORED + AUTHOR-CHECKED. Next unit: Phase 3 review of Ch. 12,
then Ch. 13 (Scale-out relational done right; C01, C04, C05, C26-precursor;
P4-P7, per BOOK-PLAN), then its review.

**Chapter 12 REVIEWED (session 27, 2026-11-26):** Phase 3 review PASSED with zero
chapter edits (the first zero-fix review in the records; the manuscript stands
at 83ef72a0). Two-expert review + fresh battery: 16/16 source spans verbatim on
the five live pages re-fetched this session, including CIO Dive's independent
"About 75 petabytes of internal data stored across 7,500 Oracle databases" carry
and InfoWorld's own Cockcroft attribution; the P-index fails-whens the chapter
quotes (P2 "Semantic translation (savepoints, PL/SQL) is assumed free"; P3 "Used
as a destination rather than a bridge"; P10 "Uniqueness/billing semantics are
quietly load-bearing from day one") byte-match PROJECT.md's P-index, and §6's
P19 faces list (C01, C41, T07, C04) matches exactly. F12's "~3 days" stays
indirect speech. Receipts in row 27. Next unit: Ch. 13 AUTHORED (Scale-out
relational done right; C01, C04, C05, C26-precursor; P4-P7; + C54 Figma,
C55 Notion, R6), then its review.
**Chapter 13 AUTHORED + AUTHOR-CHECKED (session 28, 2026-11-26):** manuscript
master `manuscript/ch13-scale-out-relational.md` ("Scale-out relational done
right"; the counter-program to Chapter 12's exits: six first-party cases, all
relational, all still relational today — C01 GitHub (schema domains → Vitess
vertical shards → row-level sharding), C04 Shopify (shop pods, online
whole-shop moves), C05 Instagram (the shard key encoded in the 64-bit ID,
2011), C26 Pinterest precursor (app-managed ID-to-shard mapping; 2022
re-evaluation pinned to Ch. 14), C54 Figma (vertical-first 2020-22, the
nine-month horizontal shard, PGKeeper peacetime guardrails), C55 Notion
(480 logical shards / 32 physical, workspace key, the 32→96 re-shard);
patterns P4 (natural tenant key, faces incl. R6 C55), P5 (the seductive
wrong key: F10, Slack's "original sin"), P6 (vertical before horizontal,
C01 + C54), P7 (movable tenants, C04), P19 previewed as Property 4 and
pinned forward to Ch. 22; the four properties as the chapter's spine, with
F10/P5 as the dedicated "seductive wrong key" section; graded exercises +
◆ diagnostic (P7: C04)). Battery: 10/10 unique URLs register-copied,
quote battery green (batch 1: 10/10 spans verbatim live; N1/N4 verified
modulo the Notion page's own `**` bold on the quoted spans; N6/H1 verbatim;
F5 via nested-quote demotion), markers each =1, 6 numbered sections, zero
em-dash/placeholders/CJK, canvas-manuscript parity exact (md5 0449190c).
Sourcing: Medium (C05, C26) dead-fetch confirmed, corroborated via search
snippets and noted in-chapter; C01's two-figures discipline quoted
separately (5.5M q/s fleet total vs 1,200,000 q/s cluster average).
Spec note: BOOK-PLAN's Ch. 13 inputs cell ("C01 (Slack/GitHub), C04, C05,
C47"; patterns "P4, P5, P6, P7, P19") is stale against the chapter map in
two respects (C47 is Chapter 1 material; the cell predates the R6
additions C54/C55) — flagged in-chapter §6 per the Ch. 6/11 convention.
Chapter commit: d94758d6 (the boundary push's result was cut mid-program;
re-pushed and verified equal: true, fetch-back md5-matched 0449190c).
Next unit: Phase 3 review of Ch. 13, then Ch. 14 (The NewSQL absorptions;
T03, T04; C25, C26, C27, C28; P9, P11, P15; + T25 Zomato reverse flow,
R6), then its review.
**Chapter 13 REVIEWED (session 29, 2026-11-26):** Phase 3 review PASSED with 7
findings fixed (receipts in row 29), headlined by the ANALYSIS-vs-P-index
attribution cluster (the P4/P5 faces and fails-whens the chapter quotes are
ANALYSIS's pattern-table cells; five spots realigned), the Shopify em-dash
quote split into two contiguous verbatim fragments, the §1 early-readings
correction (C01 read in Chapter 1, C26 in Chapter 8), and the F10 byline
upgraded to the HN page's own record ("kmavm", May 18, 2021, self-stated
"Chief Architect at Slack from 2016 to 2020" verbatim). The manuscript
stands at 059d9d30. Chapter status: REVIEWED. Next unit: Ch. 14 (The
NewSQL absorptions; T03, T04; C25, C26, C27, C28; P9, P11, P15; + T25
Zomato reverse flow, R6), then its review.
**Chapter 14 AUTHORED + AUTHOR-CHECKED (session 30, 2026-11-26):** manuscript
master `manuscript/ch14-newsql-absorptions.md` ("The NewSQL absorptions":
the moves themselves, read as transitions: T03's DoorDash buy, T04's two
faces (C27's built F1, C26's bought TiDB), and the R6 T25 reverse flow
(Zomato TiDB→DynamoDB, "NewSQL is not a terminal state"); the
re-check-the-market rule demonstrated chronologically per BOOK-PLAN's
single idea; patterns P9 (C26), P11 (C27/C28), P15 + the ANALYSIS direction
row; T03 gains a live Cockroach Labs span ("crash and burn", lossless
reversion) and T25 both its channels live-verified; graded exercises +
◆ diagnostic). Battery: 10/10 URLs register-copied, 26/26 live source
spans verbatim, 14/14 corpus fragments, markers each =1, 6 sections, zero
em-dash/placeholders; spec-state divergences flagged in §6. Chapter
status: AUTHORED + AUTHOR-CHECKED. Next unit: Phase 3 review of Ch. 14,
then Ch. 15 (The engine-swap twins; T07, T08, T16; P12), then its review.
**Chapter 14 REVIEWED (session 31, 2026-11-26):** Phase 3 review PASSED with 7
findings fixed (receipts in row 31), headlined by the O1 pattern-attribution
realignment (P-index fails-when vs ANALYSIS counter-face cell), the O4
removal of two unverifiable duration claims (the grep sweep caught the
second one in the part-verdict), and the O5 replacement of the unsupported
wire-protocol claim with sourced DoorDash spans. The manuscript stands at
33621773. Chapter status: REVIEWED. Chs. 1-14 are all authored and
reviewed. Next unit: Ch. 15 (The engine-swap twins; T07, T08, T16; P12,
P19, P20 per BOOK-PLAN), then its review.
**Chapter 15 AUTHORED + AUTHOR-CHECKED (session 32, 2026-11-26):** manuscript
master `manuscript/ch15-engine-swap-twins.md` ("The engine-swap twins": the
smallest move in the matrix, read as transitions: T07 Discord
Cassandra-to-ScyllaDB, T08's two legs (C41 UDB InnoDB-to-MyRocks, C42
Messenger HBase-to-MyRocks as the boundary case), T16 Rocksandra; C38 enters
only through T07 twin-family lens (read whole in Ch. 4); the P12 enabling
condition as the spine, with the "independently invented three times" census
read from ANALYSIS's P12 row; the C42 section honestly sizes it as a
cross-product migration per the paper's own wording; graded exercises +
◆ diagnostic). Battery: 6/6 URLs register-copied, 26/26 live source spans
verbatim, 19/19 corpus fragments byte-verified, markers each =1, 6 sections,
zero em-dash/placeholders/CJK; spec-state divergence (plan's pattern columns
P12/P19/P20 vs the map's "(P12)") recorded in §6. Chapter status: AUTHORED +
AUTHOR-CHECKED. Chapter commit: 95567c07 (equal: true). Next unit: Phase 3
review of Ch. 15, then Ch. 16 (Returns and round trips; T10, T11, T13, T19,
T20 + T23-T27 R6 outflows; P8, P20, FC5 per BOOK-PLAN), then its review.
**Chapter 15 REVIEWED (session 33, 2026-11-26):** Phase 3 review PASSED with 3
findings fixed (receipts in row 33), headlined by the §3 components-list
re-attribution to SURVEY dossier 18's verdict (the register's C41 row never
carried it) and the ANALYSIS P20 face cell restored to its full verbatim. The
manuscript stands at f56056b4. Chapter status: REVIEWED. Chs. 1-15 are all
authored and reviewed. Next unit: Ch. 16 (Returns and round trips; T10, T11,
T13, T19, T20 + T23-T27 R6 outflows; P8, P20, FC5 per BOOK-PLAN), then its
review.
**Chapter 16 AUTHORED + AUTHOR-CHECKED (session 34, 2026-11-26):** manuscript
master `manuscript/ch16-returns-round-trips.md` ("Returns and round trips": the
ten reverse-facing rows read as one class — the quiet document→relational
returns T19 (slice snippet-corroborated, Infisical, Voucherify with its
side-by-side/DMS/triggers mechanics), the small-scale key-value return T10
(Mixmax, whose page now fetches clean), the RDBMS→RDBMS pair (T11's outcome-fine/
aged-badly record with F11, and T23 Yelp's in-place standardization as the
honest mirror per ANALYSIS's line-62 cell), the outflow cluster (T24 Deliveroo's
sharding-rejection and Kafka-semantics rebuild, T26 Freecharge's vendor-reported
60% under the P16 caution against C57 PhonePe's on-prem record, T27 Bhoos's lazy
per-user return, T25 by pointer), the vector round trip both ways (T20), and
returns-vs-wrong-choices §4 carrying ANALYSIS's P20 face "NexusTrade survived
because old path intact"; patterns P8, P20, FC5 + D3's honesty; graded
exercises + ◆ diagnostic on P20's fails-when with T13 and Uber's attrition
contrast). Battery: 14/14 unique URLs register-copied, 68/68 quote targets
verbatim on fresh snapshots, 22/22 corpus fragments, markers each =1, 6
numbered sections, zero em-dash/placeholders/CJK, canvas parity exact
(0601341a). BOOK-PLAN row 16 vs chapter map divergence recorded in §6. Chapter
status: AUTHORED + AUTHOR-CHECKED. Next unit: Phase 3 review of Ch. 16, then
Chapter 17 (Backup failures: the class that kills; F02, F04, F05, F06; FC1,
opens Part III), then its review.
**Chapter 16 REVIEWED (session 35, 2026-11-26):** Phase 3 review of
`manuscript/ch16-returns-round-trips.md` passed with 3 minor findings fixed
(the §1 strict-sense return count corrected to four moves, T19's three movers
and T27, with T13 named as its own round-trip class; the "reversibility as
mattress" metaphor reworded; the §3.2 small-scale aside relabelled
"(assessment)"). Full battery re-run green on re-fetched sources: 62/62 unique
quote targets verbatim, 33/33 corpus fragments, census green (markers 1/1/1/1,
6 sections, zero em/en-dash/placeholders/CJK/double-spaces), 14/14 URLs
register-copied byte-exact with no duplicates, C57/PhonePe parenthetical
verified against Ch. 9. Chapter status: REVIEWED. Chs. 1-16 are all
authored and reviewed. Next unit: Ch. 17 (Backup failures: the class that
kills; F02, F04, F05, F06; FC1, opens Part III), then its review.
**Chapter 17 REVIEWED (session 37, 2026-11-26):** review passed with 4 findings
fixed (receipts in row 37): the restore-duration figure re-attributed from the
Digest (whose PDF times only the whole 36-hour event) to the survey dossier +
the register's 18h recovery; the repair narrative rebuilt on the post-mortem's
third incident; the SURVEY citation label corrected to Executive summary,
principle 10; the Code Spaces opening rebuilt on the eSecurity Planet page's
own sequence. Battery re-run green post-fix: 32/32 quote spans verbatim on
fresh src_r37_* snapshots, corpus fragments green, census green, 8/8 register
URLs byte-exact. Chapter status: REVIEWED. Chs. 1-16 are all authored and
reviewed; Ch. 17 now reviewed. Next unit: Ch. 18 (Wrong choice: F01, F03; FC2,
plus F10 per BOOK-PLAN's row, the session-29-flagged divergence), then its
review.
**Chapter 17 AUTHORED + AUTHOR-CHECKED (session 36, 2026-11-26):** manuscript master
`manuscript/ch17-backup-failures.md` (~20 KB, 308 lines), canvas
storage-decisions-ch17 rendered with exact parity (md5 73ea4db3). Sources fetched
fresh to src_r36_* snapshots; the four dead PR pages (DCK twice, WIRED, Ars
Technica) corroborated via search snippets and noted in-chapter; eSecurity Planet
carried as a flagged non-register corroborator for F06's mechanics. Battery green:
29/29 live-source quote targets verbatim after two author-check fixes (GitLab's
pg_dump bullet corrected to two contiguous verbatim spans and split from the
stitched "9.6 if data/PG_VERSION" misquote; Ma.gnolia's tools sentence corrected to
"they were limited in how much data they could restore"), corpus fragments green on
disk fgrep (SURVEY line 19 warrant, dossiers 24/26/27/28, REGISTER F02/F04/F05/F06,
ANALYSIS FC1 and P20 cells, P-index FC1 row, BOOK-PLAN row 17, chapter map; the
dossier-28 fix list corrected from draft "different accounts" to "separate
accounts"), census green, 8/8 register URLs byte-exact plus the flagged eSecurity
Planet URL. Chapter status: AUTHORED + AUTHOR-CHECKED. Chs. 1-16 are all authored
and reviewed. Plan and chapter map agree exactly for row 17 (recorded per the
divergence convention). Next unit: Phase 3 review of Ch. 17, then Ch. 18 (F01, F03;
FC2, plus F10 per BOOK-PLAN's row, the session-29-flagged divergence).
**Chapter 18 AUTHORED + AUTHOR-CHECKED (session 38, 2026-11-26):** manuscript master
`manuscript/ch18-distribution-failure-modes.md` (~16.5 KB, 254 lines), canvas
storage-decisions-ch18 rendered with exact parity (md5 b98d597d). Sources fetched
fresh to src_r38_* snapshots (all 7 register URLs; mongodb-user and the HN thread
at the 32,793-char fetch cap, quoted spans inside). Battery green: 28/28 quote
targets verbatim after six author-check fixes (GitHub byline date corrected to
published October 30, 2018; P5's nested-quote demotion in the face cell; the
P-index rule's second clause de-quoted, the P-index quotes only "the tenant is
the shard"; the GitHub §3 quote restored to "our application tier immediately began
directing write traffic"; a missing close-paren in the ●●● answer; a stray leading
space), corpus fragments green on disk fgrep (16/16: SURVEY line 19 warrant + the
cross-failure lines, dossiers 23/25, ANALYSIS FC2 + P5/P4 cells + the line-13
coupling, P-index FC2 + P5 rows, BOOK-PLAN row 18, chapter map), census green,
URL parity 7/7 register byte-exact (6 https + 1 http). The plan-vs-map divergence
for row 18 is recorded in-chapter: the map omits F10 and P5; the chapter follows
the plan. Chapter status: AUTHORED + AUTHOR-CHECKED. Chs. 1-17 are all authored
and reviewed (Ch. 18 authored pending review). Next unit: Phase 3 review of
Ch. 18, then Ch. 19 (F07, F08; FC3, FC4).
**Chapter 18 REVIEWED (session 39, 2026-11-26):** review passed with 2 findings
fixed (receipts in row 39): O1 the §2 F10 Year cell rebuilt on verbatim anchors
as "2017-2020 (3-year correction)" (the draft's 2013 start and 2021 end were the
comment's date, not the incident's; the verbatim anchors are the Vitess post's
"Our migration to Vitess began in 2017", its December 1, 2020 byline, and
ANALYSIS's "3-year correction"); O2 the mongodb-user thread characterized per
its own record (the post-mortem posted by 10gen's Eliot Horowitz with
Foursquare's permission) at §2, §3, and the Sources label. Fresh battery on
src_r39_* snapshots (byte-identical to src_r38): 29/29 quote targets verbatim,
16/16 corpus fragments, census green, URL parity 7/7 register byte-exact.
Chapter status: REVIEWED. Chs. 1-17 are all authored and reviewed; Ch. 18 now
reviewed. Next unit: Ch. 19 (Wrong choice: F07, F08; FC3, FC4), then its review.
**Chapter 19 AUTHORED + AUTHOR-CHECKED (session 40, 2026-12-02):** manuscript master
`manuscript/ch19-process-verification.md` (~16 KB, 253 lines), canvas
storage-decisions-ch19 rendered with exact parity (md5 93c2196c). Per BOOK-PLAN
row 19, plan and map AGREE exactly. Sources fetched fresh to src_r40_* (all 3
register URLs). Battery green: 24/24 live quote targets verbatim (conventional
markup/NBSP normalization), 12/12 corpus fragments, census green, URL parity 3/3
register byte-exact. Author-check fixes: the ●●● marker typo, the map-quote em
dash split into two fragments, the AWS opening quote restarted at its sentence
start with "February 28th, 2017" verified at the source. The Ch. 5 teaser
contract is honored (F08 read whole). Chapter status: AUTHORED +
AUTHOR-CHECKED. Chs. 1-18 are all authored and reviewed. Next unit: Phase 3
review of Ch. 19, then Ch. 20 (F09-F12; FC5, P8, P20), then its review.
**Chapter 19 REVIEWED (session 41, 2026-12-02):** two-expert review of
`manuscript/ch19-process-verification.md` (chapter 0d19acda, parity 93c2196c)
with all 3 sources re-fetched fresh to src_r41_* (sizes byte-match src_r40:
AWS 9,055 / NPR 18,903 / CF 15,231 chars). Fresh battery: 24/24 quote fragments
verbatim under the conventional normalizer (NBSP, curly glyphs, markup strip),
12/12 corpus fragments, census green (markers each =1, 6 numbered sections,
zero em/en-dash/CJK/placeholder/mid-line double-space), URL parity 3/3 register
byte-exact. Definitional checks: P-index FC3 row ("Migrations regress in the
unprofiled layer", face F08) and FC4 row ("Runbooks and automation are code and
need guardrails", face F07) read from PROJECT; ANALYSIS's FC3/FC4 cells and the
C52 ops cousin (Tinybird's 5-year CH lessons) read from ANALYSIS; SURVEY
dossier 29 ("Trusted runbooks are code...", both corollaries, "roughly four
hours") and dossier 30 ("The exemplary part is the response...") read from
SURVEY; the cross-failure warrant quoted from SURVEY's "The pattern across all
failures (assessment)"; BOOK-PLAN row 19 idea line verbatim; the Ch. 5 teaser
promise "The full post-mortem lives in Chapter 19" verified at ch05. Arithmetic
check: 9:37AM to 1:54PM PST = 4h17m, presented as the dossier's "roughly four
hours" with the rounding visible. NPR "typo" vs AWS "entered incorrectly"
framing gap kept labelled; the $150M chain (WSJ via Cyence) stays third-party.
Zero findings: no edits; the chapter stands at 0d19acda / parity 93c2196c;
canvas storage-decisions-ch19 rebuilt at parity. Chapter status: REVIEWED.
Chs. 1-19 are all authored and reviewed. Next unit: Ch. 20 (F09-F12; FC5, P8,
P20), then its review.
**Chapter 20 AUTHORED + AUTHOR-CHECKED (session 42, 2026-12-02):** manuscript master
`manuscript/ch20-wrong-choices-wrong-transitions.md` (~21.6 KB, 322 lines), canvas
storage-decisions-ch20 rendered with exact parity (md5 041da0e3). Per BOOK-PLAN
row 20: failures AGREE exactly (both "F09, F10, F11, F12"); the map's Ch. 20
line omits the pattern columns, the divergence first recorded at Ch. 13
(session 29), standing per the convention since Chapter 6. Sources fetched
fresh to src_r42_* (all 7 register URLs: NexusTrade 16,902; HN 32,793 cap;
Slack Eng 22,988 byte-match to s39; Uber 32,793 cap; Ayende 142-char dead stub
as registered; SlideShare 410-char dead stub as registered; InfoWorld 6,116).
§1 the decision layer (Part III's fourth shape) + the survey's principle-7
warrant; §2 four-row table (SR, SR/FP, FP/SR, FP) with the mixed-evidence
reading and the two registered dead-fetch carries marked; §3 F10 (the design-
time key: the HN chief-architect quote incl. the Enterprise-Grid continuation
"the idea that each tenant is fully isolated was increasingly false", the
survey's "chosen long before the pain arrives" + "the tenant is the shard",
ANALYSIS's P5 row, the 3-year-correction year cell), F11 (extends Ch. 16: the
scope note's double generalization incl. the Postgres-8.3 backward clause new
this session, the register F11 row, Ayende carried at register/ANALYSIS level,
ANALYSIS's P8 Yelp-mirror cell, the survey dossier-14 verdict), F09 (the
premise + title + two-week exit with the $590 avoided + compression nightmare
heading + tuple-decompression error + the aggregates workload verdict with the
author's own added scoping note noted as a post-publication edit + the lesson
sentence + the Mongo-native discovery + the ending split at its em dash), F12
(register row's melt-down record carried at register level with the SlideShare
dead-fetch marked; InfoWorld live: Cockcroft's SPOF/datacenter/put-everything/
break-at-different-times spans, Kalantzis's choice sentence with its ellipsis
verbatim, the 2007 launch + nearly-complete frame); §4 the shared property
(cheapest to avoid at decision time) + species table + class verdict
(assessment) + the survey's reversibility cross-failure line; §5 FC5 (P-index
+ ANALYSIS + the operator's lesson sentence), P8 (P-index rule + fails-when =
F11's species + the Yelp boundary), P20 (P-index rule + fails-when split at
its dash + ANALYSIS's face cell + the two-week receipt); §6 spec state
(failures AGREE, map pattern-columns divergence recorded, F10's double home by
record, 7 register URLs, 2 registered dead-fetches) + forward pins (Ch. 21
driver census with F10/F12/F09 faces register-anchored and F08's "none" pin;
Ch. 22's P20 gate; Part IV). Exercises ●○○/●●○/●●●/◆. Battery: 30/30 quote
fragments verbatim (12 source spans + 18 corpus fragments; 8 harness
narrative-connector artifacts inspected, all clean; normalization: NBSP,
curly glyphs, markup strip, the InfoWorld fi ligature), census green (markers
1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line
double-space), URL parity 7/7 register byte-exact (dedup). Author-check fixes
pre-push: two hyphen-at-line-end wraps de-wrapped (Whole-workspace-per-shard,
same-direction), the §6 F09 driver phrasing tightened to register anchors.
Chapter commit: 041da0e3 push message id (fetch-back = mirror = canvas tail,
equal: true, 21,550 chars). Chapter status: AUTHORED + AUTHOR-CHECKED.
Chs. 1-19 are all authored and reviewed. Next unit: Phase 3 review of Ch. 20,
then Ch. 21 (driver census).
**Chapter 20 REVIEWED (session 43, 2026-12-02):** two-expert review of
`manuscript/ch20-wrong-choices-wrong-transitions.md` (chapter c335fa6e, parity
041da0e3) with all 7 sources re-fetched fresh to src_r43_* (sizes byte-match
src_r42: NexusTrade 16,902, HN 32,793 cap, Slack Eng 22,988, Uber 32,793 cap,
Ayende 142, SlideShare 410, InfoWorld 6,116; the src_r42 staging and the
session-42 push_stage were pruned at the session boundary, recreated at open).
Fresh battery: 31/31 quote fragments verbatim under the conventional
normalizer (NBSP, curly glyphs, markup strip, fi-ligature; 8 harness
narrative-connector artifacts individually inspected, all clean), census green
(markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/
mid-line double-space), URL parity 7/7 register byte-exact (dedup).
Definitional checks: P-index FC5 row, P8 row (faces + fails-when), P20 row
(rule + fails-when split at its dash) read from PROJECT; ANALYSIS's FC5 cell,
P5 row, P8 row, P20 row read from ANALYSIS; SURVEY principle 7, dossier 3
(Netflix), dossier 5 (Slack), dossier 14 (Uber), dossier 31 (NexusTrade) and
the cross-failure reversibility line read from SURVEY; BOOK-PLAN row 20 idea
line verbatim; the register F09-F12 rows quoted at register-summary level with
both dead-fetch carries marked. 3 findings fixed (extend-never-rewrite): O1
the F09 scoping note had been called "a post-publication edit this session's
fetch shows" while the live page declares no edit and the timing was
inference, rebuilt on what is verifiable ("in the same paragraph as that
verdict ... a caveat the register's summary does not include"); O2 the F11
"this session's fetch shows it was a double generalization" phrasing tightened
to "the sentence, quoted whole, is a double generalization"; O3 the ◆ answer's
"the register files as a repair, not a failure" re-anchored to the register's
own T23 row wording ("the honest mirror of T11/F11"). Chapter commits
c335fa6e -> 06f7023b, parity 3fde093f (equal: true, fetch-back = mirror =
canvas tail); canvas rebuilt at parity. Chapter status: REVIEWED. Chs. 1-20
are all authored and reviewed. Next unit: Ch. 21 (driver census), then its
review.
**Chapter 21 AUTHORED + AUTHOR-CHECKED (session 44, 2026-12-02):** Ch. 21
"The five real drivers" authored per BOOK-PLAN row 21 (title + scope AGREE;
map adds "(cross-case analysis)"; the plan's empty pattern cell recorded per
the Ch. 11 empty-cells convention; inputs "All drivers across corpus").
Sources fetched fresh to src_r44_* (Twitter 20,928, Discord 24,280, Dropbox
22,112, InfoWorld 6,116). Structure: §1 Part IV context + survey principle 1
+ the two namings of driver 4; §2 census table (21 survey-table rows ->
4 AVAIL / 4 OPS / 3 COST / 4 CORRECTNESS / 4 SKILL + 2 residual/mixed,
mapping judgments recorded, agrees with ANALYSIS faces); §3 five drivers
with SRC-verified direct quotes (Twitter firefighting, Discord GC, Dropbox
capability + sharded-cluster spans, InfoWorld Cockcroft SPOF); §4 three
regularities + verdict (assessment) + honesty note; §5 failure rows' drivers
(F08 "none" pin, F09-F12 faces); §6 spec state + forward pins (Ch. 22
playbook, Ch. 23 seven rules); exercises ●○○/●●○/●●●/◆. Battery: 71/71 quote
fragments verbatim (8 SRC + 62 COR + 1 PROJECT map-line fragment) under a
CORRECTED newline-inclusive extractor: the session 41-43 extractor excluded
newlines and silently skipped multi-line quoted spans; re-runs with the
corrected extractor gave ch19 = 44/44 (session-41 claims stand) and surfaced
ch20's one real miss. Author-check fixes pre-push: license-renewal quote
rewrapped (the parenthetical is the survey's annotation, moved outside the
quotation marks), ●●○ exercise de-quoted, §4 third-regularity paragraph
rebuilt from the survey's em-dashed sentence split into contiguous
fragments. Ch. 20 consistency patch pushed in the same session: the
data-center quote keeps the source comma ("keep growing," Cockcroft says);
ch20 re-batteried 74/74 real fragments pass (38 SRC + 36 COR; 6 remaining
flags all narrative-between-quotes artifacts inspected clean). Consistency-
patch re-fetches (src_r44c19_*, src_r44c20_*) byte-match src_r41/src_r42
except NPR 18,903 -> 18,924 and SlideShare 410 -> 446 (live drift, quotes
still verify). Chapter commits: ch20 patch 8f5f1788, ch21 dae25474 (equal:
true, fetch-back = mirror = canvas tail; ch20 parity e24fb0e8, ch21 parity
0c4d8a6b; canvases rebuilt at parity). Chapter status: AUTHORED +
AUTHOR-CHECKED. Chs. 1-20 are all authored and reviewed. Next unit: Phase 3
review of Ch. 21, then Ch. 22 (playbook).
**Chapter 22 AUTHORED + AUTHOR-CHECKED (session 46, 2026-12-03):** Ch. 22
"The migration playbook" authored per BOOK-PLAN row 22 (title + scope AGREE;
the plan's Patterns cell EMPTY, recorded per the Ch. 11 empty-cells
convention with the map's "(P19 + P20)" governing; inputs "P19, P20
firings"). 8 sources fetched fresh to src_r46_* (Yelp 12,448, Discord 24,280
byte-match src_r45, Notion sharding 17,443, Notion re-shard 15,930, Figma
27,738, Shopify 18,259, DoorDash careers 19,128, Voucherify 32,793 cap); the
Cockroach Labs page that carried "lossless reversion" in session 30 returned
a 142-char dead stub, so that word is carried at register level with the
drift noted in §6. §1 Part IV context + the survey's line-344 regularity
("the same playbook in five dialects") + the four Part III rung pins
honored; §2 five-stage table (dual-write / backfill / shadow-read diff /
incremental cutover / rollback kept warm) with registered faces per stage;
§3 stage mechanics with SRC-verified quotes (Discord's SQLite-checkpointed
Rust migrator and "nine days!", DoorDash's four milestones and dual-read/
dual-write caption, Voucherify's side-by-side summary and DMS steps, survey
dossier 5's read-diffing carry, Notion's dark reads + discrepancy logging +
the verification-independence rule with its stated reason, Figma's
predictive shadow framework, Shopify's per-shop moves as two contiguous
fragments split at the source em dash, Yelp's reads-writes-cleanup full
span, Notion's re-shard pooler redirect, the Dropbox/C41/NexusTrade
reversibility carries); §4 the skipped-steps equation (ANALYSIS P19
fails-when verbatim) + the survey's budget line split at its em dash + the
Part III catalogue + the rungs table + the Ch. 20 P20 gate with its
fails-when split at the dash + Verdict (assessment); §5 P19 and P20 with
exact attribution (P-index rules, faces and fails-whens split at their
dashes; ANALYSIS rows incl. the R6 additions; the survey's 'where
migrations die' demoted to single quotes); §6 spec state + forward pins
(Ch. 23 seven rules, appendices); exercises ●○○/●●○/●●●/◆ (the ◆ is the
day-60 test diagnostic). Battery: 51/51 quote fragments verbatim (18 SRC on
the fresh fetches + 30 COR on the corpus files + 3 records carries: the
chapter-map line, the BOOK-PLAN inputs cell, and ch14's session-30 "lossless
reversion" span), census green (markers 1/1/1/1, 6 numbered sections, zero
em/en-dash/CJK/placeholder/mid-line double-space), URL parity 8/8 register
byte-exact (dedup). Author-check fixes pre-push: two hyphen-at-line-end
wraps de-wrapped (tool-automated, per-tenant), a second ◆ glyph in §6
narrative removed (marker census restored to 1). Chapter commit: fetch-back
equal: true, 16,996 chars; parity md5 5420a8d3, fetch-back = mirror = canvas
tail; canvas storage-decisions-ch22 rebuilt at parity. Chapter status:
AUTHORED + AUTHOR-CHECKED. Chs. 1-21 are all authored and reviewed. Next
unit: Phase 3 review of Ch. 22, then Ch. 23 (seven rules), then appendices.
**Chapter 21 REVIEWED (session 45, 2026-12-02):** two-expert review of
`manuscript/ch21-five-real-drivers.md` (chapter dae25474, parity 0c4d8a6b)
with all 4 sources re-fetched fresh to src_r45_* (char-match src_r44 exactly:
Twitter 20,928, Discord 24,280, Dropbox 22,112, InfoWorld 6,116; the
session-44 push_stage was pruned at the session boundary, recreated at open).
Fresh battery under the corrected newline-inclusive extractor: 81 raw
fragments (session 44's classified 71 plus the census table's short cell
quotes and the two escaped-nested-quote splits), 79 verified verbatim (8 SRC
spans on the fresh fetches, incl. the 362-char Twitter firefighting span,
the Discord GC span, both Dropbox spans and both InfoWorld Cockcroft spans;
the rest on the corpus files: SURVEY's Case index, cross-case section,
regularities and honesty bullets; ANALYSIS's driver synthesis + F10-adjacent
cell; REGISTER's case rows and F12/T23 driver cells; BOOK-PLAN row 21; the
P-index and chapter map) + 2 harness artifacts (the backslash-escaped nested
quotes, consistent with ch20's 18 escapes), zero real fails. Census green
(markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/
mid-line double-space), URL parity 4/4 register byte-exact. Definitional
checks: the census mapping verified row by row against the survey Case index
(21 rows -> 4 AVAIL / 4 OPS / 3 COST / 4 CORRECTNESS / 4 SKILL + 2 residual,
counts exact); the three recorded judgments verified (Alibaba dual at SURVEY
lines 337-338; LinkedIn in no ANALYSIS driver cell; YouTube absent from all
five narrative company lists, carried as the growth finding); ANALYSIS face
agreement exact; the two namings verified (survey principle 1 "transactional
guarantees" vs "correctness requirements" in the cross-case titles, ANALYSIS
and BOOK-PLAN); F08's "none" pin consistent with Ch. 19 §6; the Dropbox
reversibility sentence carried at survey level with the register's DCD-cited
record noted; verdict (assessment) present; §6 spec state verified (title
AGREE, BOOK-PLAN's pattern cell empty per the Ch. 11 empty-cells convention).
ZERO findings, no edits; the first zero-fix review since Ch. 12 (session
27). Manuscript stands at dae25474 / parity 0c4d8a6b; ch21 canvas at parity.
Chapter status: REVIEWED. Chs. 1-21 are all authored and reviewed. Next
unit: Ch. 22 (playbook, P19 + P20), then Ch. 23 (seven rules), then
appendices.
Ch. 22 REVIEWED (session 47, 2026-12-03: Phase 3 passed with 6 findings fixed,
the first multi-fix review since Ch. 20 (session 43)). All 8 sources re-fetched
fresh (src_r47_*: Yelp 12,448, Discord 24,280, Notion sharding 17,443, Notion
re-shard 15,930, Figma 27,738, Shopify 18,259, DoorDash 19,128, Voucherify
32,793 cap; all byte-match src_r46); the Cockroach Labs page returned LIVE
again (10,426 chars vs the authoring session's 142-char stub) and carries
"ensuring easy and lossless reversion in the event something went wrong"
verbatim, so the §6 carry was upgraded to source-verified with the drift
noted. Fresh battery: 51/51 quote fragments verbatim (newline-inclusive
extractor; 20 with SRC hits on the fresh fetches incl. the CRL span, the rest
on SURVEY/ANALYSIS/REGISTER/P-index/BOOK-PLAN/ch14-ch21), census green
(markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/
mid-line double-space), URL parity 8/8 register byte-exact. Definitional
checks: the five-stage face table verified row by row against the register
rows (T07/T03/T19 dual-write and backfill spans, C54's full logical
replication + the post's own filtered-replication avoidance span, C55's dark
reads, T23's reads-first sequencing, T27's lazy per-user, C39/T12
reversibility, C41 dossier 18, T13's two-week round trip); the four em-dash
splits verified at source (Shopify's "across shards—entirely online" source
dash, SURVEY line 554's budget line, both P-index fails-when dashes); the
four Part III rung pins verified in ch17 §6 ("first rung"), ch18 §6
("inherits the partition drill and the per-shard alarms as rungs"), ch19 §6
(the four-rungs list verbatim) and ch20 §6 ("is built on P19 and P20" +
"reversibility gate"); the survey's cross-failure line's three preserved
forms verified; ANALYSIS's P19 rows + R6 additions verbatim; BOOK-PLAN rows
22-23 verified. 6 findings fixed (extend-never-rewrite): O1 the §2 face-table
"four database families and three migration directions" counts had no corpus
anchor, rebuilt on register rows (relational in-place C04/C54/C55/T23/C41
through wide-column T07, distributed SQL T03, document/KV returns T19/T27,
object storage C39/T12); O2 §3's "InnoDB rollback replicas named by
ANALYSIS's P20 cell" -> the P-index's P20 faces cell (ANALYSIS names only
C39, C41, T13/F09); O3 the ●○○ answer's "per-tenant online splits"
contradicted the survey's channel-ID sharding (per-tenant is the F10 wrong
key the book itself teaches), rebuilt as "online splits re-sharding messages
by channel ID"; O4 the §6 CRL live-drift note updated (span now
source-verified, authoring-session stub drift noted); O5 §1's "P20 as its
guard rail" is not in ch11, aligned to ch11's "the two reading lenses"; O6
§5's "the rule's dash" -> "the fails-when's dash" (the dash lives in the
fails-when cell). Chapter parity 5420a8d3 -> fa5fceb8 (equal: true, 17,392
chars; fetch-back = mirror = canvas tail; canvas rebuilt). Chapter status:
REVIEWED. Chs. 1-22 are all authored and reviewed. Next unit: Ch. 23 (seven
rules), then appendices.
**Chapter 23 AUTHORED + AUTHOR-CHECKED (session 48, 2026-12-03):** Ch. 23
"The decision framework" authored per BOOK-PLAN row 23 (title + scope AGREE;
inputs "P-index whole"; the Part IV table has no Patterns column, consistent
with rows 21-22). 7 sources fetched fresh to src_r48_* (Stack Overflow/Craver
17,750, GitHub 14,948, Slack 22,988, Twitter 18,967, InfoQ 13,531, Cockroach
Labs 10,426 live again, Dropbox 6,498 fetched but not quoted: the chapter
Sources list six direct-quote pages). §1 Part IV context + the survey's
framework section ("A decision framework, distilled from the cases", SURVEY
line 347) + the survivor-shape discipline note; §2 the seven-rule table (Rule
| Survey text | Pattern rows | Faces and failures) with two readings (all 20
pattern rows covered; two rules carry registered failure faces, F10 on rule 3
and T13/F09 on rule 7; the backup, distribution and process classes enforce
from outside the table, which is why Ch. 22's rungs bolt onto rule 7); §3 the
rules at the sources with SRC-verified quotes (Craver's "SQL Server as our
single source of truth." and the CPU-utilization span; GitHub's SQL linters
and "In addition to vertical partitioning to move database tables, we also
use horizontal partitioning (aka sharding)."; Slack's "Vitess now serves 99%
of our overall query load." with the hotspots bullet, rules 1 and 3 split at
the survey dashes, 'only 2 more splits' and 'original sin of early Slack
infrastructure' demoted; Twitter's email-uniqueness stake and the
mix-and-match price side; the Pinterest receipt per the InfoQ report, P9's
loop and P15 verbatim; Cockroach Labs' "ensuring easy and lossless reversion
in the event something went wrong" re-verified live, the day-60 test, F06 and
T13 carries; survey recommendation 3 as the ops-cost test and recommendation
1 as the converged-engine default); §4 how the rules bind each other (rule 4
outranks rule 1, rule 3 guards rule 2, rule 5 tiebreaks 1 against 6, rule 6
disciplines rule 1, rule 7 binds all) + Verdict (assessment); §5 the
P-index-whole mapping rule by rule (P1/P10/P11 rule 4; P2/P6/P18 rule 2;
P4/P5/P7/P13 rule 3; P8/P16/P12 rule 5 with P12 doubled into rule 6;
P9/P15/P14 rule 6 with P14 doubled into rule 7; P17 rule 1; P19/P20 rule 7) +
the five failure classes as the framework's negative space + the Ch. 21
driver census as the rules' inputs; §6 spec state (the survey's full rule
texts as governing wording, split at their dashes for rules 1 and 3; one
recorded divergence: the appendix rows still carry pre-R6 scope cells, A
stopping at C47/T20 and C at five deferrals and three watch-lists, flagged
rather than obeyed) + the hand-off to the appendices; exercises
●○○/●●○/●●●/◆ (the ◆ runs the seven rules on the reader's own system).
Battery: 50/50 quote fragments verbatim (newline-inclusive extractor; 11 with
SRC hits on the fresh fetches, the rest on SURVEY/ANALYSIS/REGISTER/P-index/
BOOK-PLAN and ch13-ch21), census green (markers 1/1/1/1, 6 numbered sections,
zero em/en-dash/CJK/placeholder/mid-line double-space/hyphen-at-line-end),
URL parity 6/6 register byte-exact (dedup). Author-check fixes pre-push (10
edits): the P17 phrasing cleaned with the P-index quote properly quoted; the
Twitter/Discord test quote rewrapped off the "Twitter/" line end; the CRL
drift note rebuilt to point at Ch. 22 §6's note; the "per the InfoQ report"
attribution added to the Pinterest receipt; P15's "other face" cleaned to a
pure quote; the appendix stale cells reworded away from en-dash-heavy
verbatim cells; an unanchored successes-and-failures claim removed; §2's
"three rules carry a failure" corrected to two; "seven direct-quote pages"
corrected to six; the unanchored driver-complaint claim replaced with the
census-backed count (ops burden and cost at scale carry 7 of the census's 21
rows). Chapter commit ae4e4dac: fetch-back equal: true, 18,997 chars; parity
md5 f91be2a1, fetch-back = mirror = canvas tail; canvas
storage-decisions-ch23 rebuilt at parity. Chapter status: AUTHORED +
AUTHOR-CHECKED. Chs. 1-22 are all authored and reviewed; Ch. 23 authored.
Next unit: Phase 3 review of Ch. 23, then the appendices (the book's final
unit).
Ch. 23 REVIEWED (session 49, 2026-12-03: Phase 3 passed with 2 findings
fixed). All 7 sources re-fetched fresh to src_r49_* (Craver 17,750, GitHub
14,948, Slack 22,988, Twitter 18,967, InfoQ 13,531, Cockroach Labs 10,426
live, Dropbox probe 6,498; all byte-match src_r48; Dropbox fetched but not
quoted, probe only). Fresh battery: 50/50 quote fragments verbatim
(newline-inclusive extractor; the two long glyph spans, the survey's 3x
ops-cost test and P9's arrow loop, verified in-sandbox after the bash
normalizer mangled the multiplication and arrow glyphs; 11 with SRC hits on
the fresh fetches, the rest on the corpus files), census green (markers
1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line
double-space/hyphen-at-line-end), URL parity 6/6 register byte-exact.
Definitional checks green: the seven-rule table's pattern rows cover all
twenty P-rows with no rule under two rows; the two failure-face rules are
exactly F10 (rule 3) and T13/F09 (rule 7); the survey anchors verified
(heading line 347, rules 1-7 at lines 349-355, recommendations 1 and 3 at
lines 553 and 555); the rule-1 and rule-3 dash splits verified at source
halves; the CRL "lossless reversion" span re-verified live; the P-index face
anchors spot-checked row by row (P4/P5/P7/P13, P10/P11/P1, P12, P17, P18's
Durable Objects, P20's C39/T13/F09/C41, rule 7's Discord/MyRocks/Dropbox
parenthetical); F06's Code Spaces zero-reversibility carry verified against
the register; the verdict's twenty-one/twelve counts anchored to the Ch. 21
census (21 rows) and F01-F12; the §6 appendix stale-scope flags verified
against BOOK-PLAN's appendix rows (A at C01-C47/T01-T20, C at D1-D5/W1-W3)
and the corpus's R6 state. 2 findings fixed (extend-never-rewrite): O1 §5's
rule-1 account named only P17 while §2's rule-1 column also carries P3
(boundary) and P15 (contrast), leaving P15's doubling unrecorded; the rule-1
sentence now reads P3 and P15 in, with P15's doubling from rule 6's cluster
recorded. O2 the ●●○ answer's "twenty engineers is P8's regime" asserted a
corpus-backed numeric regime that P8 does not define (its faces are the
three-engineer Instagram row and the small-team rows); rephrased to "twenty
engineers sits inside P8's territory". Chapter parity f91be2a1 -> 55ddc4b1
(295 lines, 18,997 chars; fetch-back = mirror = canvas tail; canvas rebuilt).
Chapter status: REVIEWED. Chs. 1-23 are all authored and reviewed. Next
unit: the appendices (A case register, B methodology, C open questions), the
book's final unit, with the stale appendix scope cells corrected at
authoring.
Appendices AUTHORED (session 50, 2026-12-03): the book's final unit, one
manuscript `manuscript/appendices.md` with Appendix A the case register
(all C01-C66, T01-T30, F01-F12 compressed, one row each), Appendix B the
evidence ladder and the gathering method (FP/VP/PR/SR, the four ladder
rules, the six gather rounds, the survey's three reading rules), Appendix
C the deferrals D1-D8, the watch-list W1-W5 and the survey's five open
questions. The plan's stale appendix scope cells flagged and corrected in
§5 (A was C01-C47/T01-T20, C was D1-D5/W1-W3, both pre-R6). Battery, all
in-sandbox: 121/121 register and ledger IDs covered exactly once; all 108
C/T/F family and Ev cells match the register; every gist figure traced to
its source row; census green (markers 1/1/1/1, 6 numbered sections, zero
em/en-dash/CJK/placeholder/double-space/hyphen-at-EOL); survey and
register quote fragments verified verbatim on disk; the §6 anchor table
verified against the chapter map. No external pages quoted, so no fresh
web fetch round was needed. Manuscript 321 lines, 27,256 bytes.
Chapter commit e2544e86; canvas storage-decisions-appendices at parity.
Appendices REVIEWED (session 51, 2026-12-03): Phase 3 passed with 2
findings fixed (extend-never-rewrite). O1 Appendix C's D7 item dropped the
STATE item's word "production" ("document-family case" for the ledger's
"document-family production case"); restored, matching D6's sibling
phrasing. O2 §1's compression rule claimed every figure was checked
"against the register row it compresses", but the 13 deferral and
watch-list rows were checked against the survey-ledger rows, which have no
register row; §1 now says the gists compress the corpus cells they
summarize (register for C/T/F, the survey ledger for D/W) and every figure
was checked against the corpus row it compresses. Fresh engine, zero code
shared with the authoring battery, with must-fail self-tests (a mutated
ID, a mutated family cell and an invented figure were all required and
caught): 121/121 IDs; family/Ev cells register-exact; all gist figures
traced; D/W items vs STATE rows; census green; survey, register, STATE and
CONVENTIONS fragments verbatim; §5 stale cells vs BOOK-PLAN lines 55/57;
§6 anchors vs the chapter map. Chapter parity 47664ddb → 45630177 (322
lines). Chapter commit 459e18ab; canvas rebuilt at parity.
Book close-out protocol RUN (session 52, 2026-12-03): the book is
COMPLETE. Unit census: session-log rows 4-49 give each of the 23 chapters
an authoring + Phase 3 review pair, rows 50-51 the appendices, rows 1-3
the survey phase, all DONE. Manuscript census: 26 files in `manuscript/`
(front matter, BOOK-PLAN, 23 chapter masters, appendices), every master
non-empty; canvas parity rebuilt 24/24 (the platform had re-normalized
ch01's canvas, stripping a blank line, and trailing newlines elsewhere;
the repo masters are the master of record, so every reading canvas was
rebuilt from its master and verified byte-exact). Errata ledger
re-confirmed without folding: ch11 §6 (BOOK-PLAN's "T01-T20 survey" cell,
"written when the register held twenty rows"), ch13 §6 (the Ch. 13 inputs
cell stale against the map, naming C47; the Ch. 18 F10 divergence), ch15
§6 (the plan-vs-map pattern-column divergence), ch23 §6 + appendices §5
(the appendix scope cells, flagged rather than obeyed), and Standing
to-do 5 (SURVEY dossier 4's citation note; C43/C53 chapter-home gap) all
still flagged where they were found, none silently fixed. Charter fence
restated: scope as approved at the session-1 gate (4-part, 23-chapter
structure plus appendices A/B/C; audience working engineers and
architects, technical depth over executive framing); evidence fence
register-first with gather-time URLs never reconstructed, evidence levels
stated, hindsight labelled "Verdict (assessment)", figures unaudited
where vendor- or self-reported; the survey feeds the book and never edits
it; the book's guidance is distilled from the documented public record,
and the deferral ledger D1-D8 with the watch-list W1-W5 mark what it does
not know. One open presentation item, recorded not folded: the front
matter (`manuscript/00-front-matter.md`) remains its bootstrap draft
(v0). THE STORAGE DECISIONS ATLAS IS COMPLETE: 23 chapters + 3 appendices,
66 cases, 30 transitions, 12 failures, every unit authored and
adversarially reviewed.
**Pause status:** the 2026-10-21 pause was lifted at resume (2026-11-25), session
4 opened per the repo Cold resume protocol (mirror verified vs repo, HEAD 287f6b3).
This repo remains self-sufficient for a cold resume from GitHub alone.

---

## Master Pattern Index (P-index)

Each pattern has: the decision rule, the faces (documented cases), and the
fails-when condition. Case/transition/failure IDs refer to `corpus/REGISTER.md`.

| ID | Pattern | Faces | Fails when |
|---|---|---|---|
| P1 | **Availability-first, app-side reconciliation**: for partition-tolerant writes, push conflict resolution to the application, which knows the semantics | C10 (Dynamo) | Copied by teams without the app-side discipline — the trade needs semantics the app must own |
| P2 | **Workload-match the migration**: split by access pattern, not one flagship product | C46 (Amazon Oracle exit: ledger→DynamoDB, transactional→Aurora, analytics→Redshift) | Semantic translation (savepoints, PL/SQL) is assumed free — the savepoint-timeout friction |
| P3 | **Managed primitive ≠ production database**: transitional stops can be unreliable at volume | C15 (Netflix's SimpleDB stop) | Used as a destination rather than a bridge |
| P4 | **Natural tenant key sharding**: keep SQL, split along a real-world boundary (user, channel, shop, domain) | C01, C04, C05, plus C26 | No natural tenant exists, or the key is chosen late |
| P5 | **The seductive wrong key**: "the tenant is the shard" is the most seductive wrong choice in SaaS | F10 (Slack workspace-per-shard, its "original sin") | Tenant granularity is coarser than the hot unit — big tenants become immovable hotspots |
| P6 | **Vertical before horizontal**: split table groups (domains) before splitting rows | C01 (GitHub domain splits) | Joins across domains are still needed by the app |
| P7 | **Movable tenants beat rehashing**: make the tenant relocatable instead of statically hashed | C04 (Shopify shop moves) | The runtime isn't podded — per-tenant state is scattered |
| P8 | **Team size is an architectural input**: the engine your small team can operate wins | C05 (Instagram, 3 engineers), C02, C03 | Used to excuse avoidable learning: skill justified a move whose published mechanics were overstated (F11, Uber) |
| P9 | **The adoption learning loop**: adopt → break → build simple → evaluate honestly → buy the converged engine | C26 (Pinterest: NoSQL broke → ShardDB → TiDB) | The honest re-evaluation step is skipped — one bad era becomes permanent infrastructure |
| P10 | **Consistency bought back expensively**: every team that gave up strong consistency for availability bought it back later | C36 (Twitter Manhattan's 2016 strong-consistency retrofit) | Uniqueness/billing semantics are quietly load-bearing from day one |
| P11 | **Latency as the price of correctness**: accept higher per-op latency rather than give up transactions | C27 (F1/Spanner), C28 (OceanBase) | The workload can't hide the latency (no async app patterns) |
| P12 | **Engine swap, same protocol**: replace storage internals, keep schema/protocol/ops — the lowest-blast-radius move | C41 (InnoDB→MyRocks), T07 (Discord→ScyllaDB), C16 (Rocksandra) | The pain is in the data model or query layer, not the storage engine |
| P13 | **The fixed-shard-count debt**: a fixed split budget is deferred architecture with a known due date | C40 (Dropbox Edgestore: "only 2 more splits") | Splits are spent without planning the escape |
| P14 | **Engine-agnostic abstraction as escape hatch**: decouple the API from the engine so the engine becomes replaceable | C40 (Dropbox Panda), C39 (Magic Pocket bidirectional S3↔Pocket) | The abstraction leaks the engine's semantics into the app |
| P15 | **Build only what converges**: the builds that paid off became platforms or open source; the internal-only builds delivered less than the 2026 product | C41/C42 (MyRocks), Vitess (C01-adjacent), C23/C24 (M3, Atlas open-sourced) vs. C09 (Espresso), C36 (Manhattan), C37 (Schemaless) | No open-source or platform plan — the team bears full maintenance forever |
| P16 | **Cost at scale drives the largest migrations**: licenses, servers, and storage margins, not fashion | C39 (Magic Pocket), C41 (MyRocks halving), C46/C28 (Oracle exits) | Cost is vendor-reported and unaudited — verify before generalizing |
| P17 | **Bold system, boring components**: inside a bold architecture, choose the boring engine | C39 (Magic Pocket's sharded-MySQL Block Index) | The boring component becomes the bottleneck — then a targeted swap (P12), not a rebuild |
| P18 | **Distribute the app, keep the DB single-writer**: shard the application and give each shard an embedded, serialized database | C43 (Cloudflare Durable Objects) | Cross-shard analytics or global queries are needed — per-object ceilings |
| P19 | **The migration playbook**: dual writes → backfill → shadow reads with diffing → incremental cutover per tenant/shard → rollback kept warm | C01 (Slack read-diffing), C41 (MyRocks staged), T07 (Discord checkpointed migrator), C04 (per-shop moves) | Any step skipped — especially the diff/verification tooling, "where migrations die" |
| P20 | **Reversibility is the survival requirement**: if your plan cannot return to the old system on day 60, it is not a plan | C39 (bidirectional replication), T13/F09 (NexusTrade's two-week round trip survived only because the old path was intact), C41 (InnoDB rollback replicas) | The old path is dismantled at cutover — the first post-migration regression becomes unrecoverable |

**Failure-mode classes (cross-cutting, used in Part III):**

| ID | Class | Faces |
|---|---|---|
| FC1 | Backups are the failure class: unverified, co-located, or in-blast-radius copies are not backups | F02, F04, F05, F06 |
| FC2 | Distribution creates new failure modes (unmonitored shard growth, split-brain failover) | F01, F03 |
| FC3 | Migrations regress in the unprofiled layer | F08 |
| FC4 | Runbooks and automation are code and need guardrails | F07 |
| FC5 | "Purpose-built" is marketing until measured on your queries | F09 |

---

## Chapter map

**Part I — The families: one engine each, several cases each (Ch. 1–10)**
- Ch. 1 Relational: three ways to stay relational — C01, C02, C03 (+ C61 OpenAI, C56 Zerodha counter-weights, R6)
- Ch. 2 Document: three reasons, one aggregate — C06, C07, C08, C09 (BOOK-PLAN spec inputs; incl. T10/T19 preview: P2, P15)
- Ch. 3 Key-value: one pattern, three scales — C10, C11, C12, C13 (BOOK-PLAN spec inputs; C10 is the design origin): P1, P2, P16
- Ch. 4 Wide-column: three fleets and the JVM cure — C14, C15, C16, C38 (+ C36 Twitter's Cassandra era; BOOK-PLAN spec inputs): P3, P9, P12
- Ch. 5 Columnar: fan-in and fan-out — C17, C18, C19 (T05, T06 Cloudflare; F08/FC3 preview; BOOK-PLAN spec inputs): P2
- Ch. 6 Graph: three jobs — C20, C21, C22 (BOOK-PLAN spec inputs; family rule + P15 contrast; BOOK-PLAN's P2 cell flagged in chapter §6)
- Ch. 7 Time-series: the family both giants built — C23, C24 (+ F09 counter-case, T17; BOOK-PLAN spec inputs): P15, FC5
- Ch. 8 NewSQL: three triggers, one destination — C25, C26, C27, C28 (T03, T04; BOOK-PLAN spec inputs): P9, P11, P15
- Ch. 9 In-memory: memcached plus your ops wrapper — C29, C30, C31 (+ C57/C60 Aerospike at Indian scale, on-prem, R6): P1, P8 (+ P16 caution per ANALYSIS; T26 preview)
- Ch. 10 Vector: where the index lives — C32, C33, C34, C35

**Part II — The transitions (Ch. 11–16)**
- Ch. 11 The transition matrix: how to read it — T01–T30 survey
- Ch. 12 Relational exits — T01, T02 (+ C15, C36, C46 history; BOOK-PLAN spec inputs)
- Ch. 13 Scale-out relational done right — C01, C04, C05, C26-precursor (P4–P7) (+ C54 Figma, C55 Notion, R6)
- Ch. 14 The NewSQL absorptions — T03, T04, C27, C28 (+ T25 Zomato reverse flow, R6)
- Ch. 15 The engine-swap twins — T07, T08, T16 (P12)
- Ch. 16 Returns and round trips — T10, T13, T19, T20 (+ T11 Uber; + T23–T27 R6 flows: Yelp standardization, Deliveroo/Zomato/Freecharge outflows, Bhoos return)

**Part III — The failures (Ch. 17–20)**
- Ch. 17 Backup failures: the class that kills — F02, F04, F05, F06 (FC1)
- Ch. 18 Distribution's own failure modes — F01, F03 (FC2)
- Ch. 19 Process and verification failures — F07, F08 (FC3, FC4)
- Ch. 20 Wrong choices, wrong transitions — F09, F10, F11, F12

**Part IV — Synthesis (Ch. 21–23)**
- Ch. 21 The five real drivers (cross-case analysis)
- Ch. 22 The migration playbook (P19 + P20)
- Ch. 23 The decision framework (seven rules)

**Appendices**
- A. The case register (from `corpus/REGISTER.md`)
- B. Methodology and the evidence ladder
- C. Open questions, deferrals, and watch-lists

Status: BOOK COMPLETE session 52 (close-out protocol run: unit census, manuscript census, canvas parity 24/24, errata ledger re-confirmed, charter fence restated); 23 chapters + 3 appendices, all authored and reviewed.

---

## Session log

| # | Date (IST) | Unit | Status | Notes |
|---|---|---|---|---|
| 1 | 2026-10-20/21 | Bootstrap + Phase 1 gate | DONE | Survey R1–R4 complete; register C/T/F built; P-index P1–P20; 23-chapter map; Knowledge topics created; root staging pruned once → masters kept in Knowledge topic, then pushed to repo; scope APPROVED (4 parts / 23 chapters), audience = working engineers/architects |
| 2 | 2026-10-21 | R5 freshness pass (user-directed) | DONE | 6 new cases (C48–C53), 2 new transitions (T21–T22); W2 refined, W3 substantially resolved, W4 added; honest negatives D6/D7; Ch. 1 inputs verified current; records pushed (ALWAYS-SYNC) |
| 3 | 2026-10-21 | R6 verification pass (user-directed: compare a third-party report's case list against the corpus; register the misses) | DONE | 13 new cases (C54–C66), 8 new transitions (T23–T30), T19 extended (Voucherify); D8 (Razorpay/Swiggy negatives), W5 (OpenAI write-scaling); Zerodha's three CH stories verified first-party via z-connect; records pushed (ALWAYS-SYNC) |
| 4 | 2026-11-25 | Ch. 1: Relational — three ways to stay relational | DONE | Cold resume from GitHub (mirror verified vs repo, HEAD 287f6b3); session-open row pushed (commit 4df2bb2, md5-verified); chapter master `manuscript/ch01-relational.md` (~23 KB): 3 topologies + C56/C61 counter-weights + C37 twin, P4/P6/P7/P8, graded exercises + ◆ diagnostic; SURVEY 22a/22b dossiers + 7 source-notes rows folded; all pushes byte-verified. Phase 3 review pending |
| 5 | 2026-11-25 | Phase 3 adversarial review of Ch. 1 | DONE | Two-expert review of `manuscript/ch01-relational.md`, fresh machine battery + live-source probes. Findings: O1 fleet-figures cite corrected to the MySQL 8.0 post (live-verified); O2 first-resharding quote misattributed to the Vitess history page: primary found (Percona interview, quote verified live), REGISTER C47 amended, chapter/recanvas fixed; O3 C53→"Chapter 18" cross-pin wrong: un-pinned, planning gap logged (to-do 5); clean: 17/17 exact URLs in register, 14/14 register IDs, 9/9 pattern IDs, 24/24 figure/quote targets in corpus, exercise/grading census ✓, live probes: Craver 2013, OpenAI, Zerodha/FOSS/DungBeetle, Uber MVCC, GitHub 8.0 all hit. Chapter status: REVIEWED. |
| 6 | 2026-11-25 | Ch. 2: Document — three reasons, one aggregate | DONE | Chapter master `manuscript/ch02-document.md` (~18.6 KB): C06/C07/C08 as three reasons + C09 Espresso build-dwell (P15), fit-test table, T10/T19 exits preview (P2), graded exercises + ◆; battery: 10/10 register IDs, 3/3 pattern IDs, 9/9 exact URLs in register, 11/11 figure/quote targets in corpus, markers ✓; live probes: eBay quote, Stripe 99.999, Espresso claims, Sailthru 40 TB/120 nodes verbatim ✓; Mixmax page fetch thin (register-corroborated); Voucherify ~30% figure is the author cross-post's claim: citation extended (URL from register C65), marked self-reported. Next: Phase 3 review of Ch. 2, then Ch. 3 |
| 7 | 2026-11-25 | Phase 3 adversarial review of Ch. 2 | DONE | Fresh reviewer battery re-run green (all register IDs valid, 3/3 pattern IDs, all URLs in register, no placeholders/em-dashes). Four objections resolved: O3 wording "Three companies" corrected to "Teams" (four organizations in three reasons); O7 absolute "never open-sourced or productized" softened to "stayed internal, no release or productization on record as of the 2012 post"; O11 aggregate-survival inference in T10 marked as reviewer assessment; O12 "Chapter 9 in reverse" pin replaced with the ops-burden driver (Ch. 21). Three edit-tool slips during fixing caught and repaired before push. Chapter status: REVIEWED |
| 8 | 2026-11-25 | Ch. 3: Key-value — one pattern, three scales | DONE | Chapter master `manuscript/ch03-key-value.md` (~15.5 KB): C10 Dynamo SOSP 2007 as design origin, C11 Amazon Financial Ledger (giant scale), C12 Duolingo (product scale), C13 Mixmax (small scale); P1/P2/P16 (+C36 uniqueness preview, C46 held for Ch. 12); graded exercises + ◆ diagnostic. Battery green: 6/6 register IDs, 4/4 pattern IDs defined, 5/5 exact URLs in register, markers each =1, zero em-dash, zero placeholders. Live probes: Dynamo PDF phrases ("inefficiencies and limit scale"), AWS Oracle-exit (120 TB, 40%, 70%, Financial Ledger), Duolingo TTL/60 lessons ✓. Quote fix: "too simplistic for any application" converted to sourced paraphrase; no fetch of the SOSP PDF survives past ~5 pages (extraction cap) and the phrase does not occur in the fetched portion, so no verbatim attribution is kept. Next: Phase 3 review of Ch. 3, then Ch. 4 |
| 9 | 2026-11-25 | Phase 3 adversarial review of Ch. 3 | DONE | Two-expert review + fresh machine battery green (6/6 register IDs, 4/4 pattern IDs defined, 5/5 exact URLs in register, 9/9 corpus quote/figure targets; live probe: the C36 quote "one email address may get attached to two accounts" verified verbatim on the Manhattan strong-consistency post; Duolingo "31 billion" = register's "31B", corroborated; markers each =1, zero em-dash/placeholders). Four objections fixed: O1 reflow artifact (stranded "the" before the cart sentence) reflowed; O2 "ancestor of Cassandra, DynamoDB, and most eventually consistent stores" trimmed to the register-supported "ancestor of Cassandra and DynamoDB"; O3 "P3-adjacent under the project's reading" misread P3 (Mixmax used the managed primitive as a destination at small scale, where P3's volume caution does not bind) reworded; O4 "the intake lives in the transition chapters" pinned to Chapter 12 (BOOK-PLAN C-home). Chapter map Ch. 12 line matched to BOOK-PLAN (C46 added). One edit-tool slip at session open (stray placeholder written into PROJECT.md) caught and reverted byte-identically before push. Chapter status: REVIEWED |
| 10 | 2026-11-25 | Ch. 4: Wide-column — three fleets and the JVM cure | DONE | Chapter master `manuscript/ch04-wide-column.md` (~19.9 KB, byte parity with canvas except 6-line front matter): C14 Apple planetary fleet (160,000+/100 PB/1,000+ clusters, PR; FoundationDB thread = D1 press-only), C15 Netflix Oracle→SimpleDB stop→Cassandra (P3 canonical face), C16 Instagram Rocksandra engine transplant (P12 purest face), C38 Discord Mongo→Cassandra→ScyllaDB full-treatment exit (FP; 177→72 nodes, 3 months→9 days migrator), C36 Manhattan companion (P10, full arc Ch. 12); patterns P3/P9/P12; cure-ladder comparison; graded exercises + ◆ diagnostic. Battery green: 5/5 register IDs, 10/10 exact URLs in register, 6 sections, markers each =1, zero em-dash, zero placeholders. Live probes: Discord blog quotes verbatim ("manually reboot and babysit", 177→72, 9 TB vs 4 TB, "improved drastically"); DevPro Journal carries Apache fleet credits verbatim; InfoWorld Netflix quotes verbatim; New Stack Rocksandra page truncated at 32,793-char fetch cap, corroborated via search snippets (planetcassandra P99 25-60ms GC detail; source NOT in register, noted for survey pass). Quote-hygiene fix at authoring: "proved unreliable at their volumes" was survey paraphrase, quote marks removed and reworded. Push verified in-program (fetch-back equal: true, 19,943 bytes; corrupted-transcription avoidance: content read in-sandbox, not transcribed). |
| 11 | 2026-11-25 | Phase 3 adversarial review of Ch. 4 | DONE | Two-expert review + fresh machine battery green (8/8 register IDs incl. D1/T07/W1, 10/10 exact URLs in register, 9/9 quote/figure targets in chapter, markers each =1, zero em-dash/placeholders; battery whitespace-normalized after line-wrap false negatives). Four objections fixed: O1 Manhattan motive overstated ("built response to eventual-consistency limits" vs register's "built for millions QPS low latency"; 2016 retrofit is where consistency limits surfaced) and the garbled "later built its own store first" sentence, rewritten with the survey dossier 12 ladder MySQL → Cassandra → Manhattan made explicit; O2 Discord "no downtime" claim removed (neither register source carries it; InfoQ and the blog verified live; reworded to "staged migration with messages migrated last", blog-supported); O3 "the register's verdict" on SimpleDB corrected to "the survey's verdict, dossier 3" (register summary carries no unreliability wording); O4 Instagram pain paren "(write amplification and GC on JVM heaps)" narrowed to "(read latency traced to GC issues)" (planetcassandra and the New Stack snippet corroborate the GC/read framing; write amplification is only class-level in the survey's engine-swap synthesis). Pattern census: P3/P9/P12 load-bearing (spec), P10/P19 load-bearing forward pins (Ch. 12/Ch. 15+22), P8 retained (load-bearing in the ●●○ worked answer: operator capacity). Live probes: InfoWorld carries the quotes but not the 2008 outage (chapter already marks it register-recorded); DevPro Netflix "10,000 instances" verbatim; InfoQ confirms nine days/three months. Chapter status: REVIEWED. Chapter commit e24874ad (equal: true). Next: Ch. 5 |
| 12 | 2026-11-25 | Ch. 5: Columnar — fan-in and fan-out | DONE | Chapter master `manuscript/ch05-columnar.md` (~17.4 KB, byte parity with canvas except 6-line front matter): per BOOK-PLAN ("why the same engine serves a CDN, a trading terminal, and a particle detector"); C17 Cloudflare fan-in (T05 CitusDB-Postgres→ClickHouse at 6M req/s; T06 Elasticsearch logs→"much smaller" cluster, inserter CPU/mem "reduced by eight times", FP), C18 Bloomberg fan-out (VP; "querying about a hundred million securities all at once"; on-prem immutable; ZooKeeper stress during MergeTree clones→DR drills + Keeper), C19 CERN LHCb (PR; metadata on 10B events, 1000+ attributes), F08 opened as the FC3 teaser ("massive lock contention" in the engine mutex; full read Ch. 19); patterns P2 + FC3 preview; one-engine-three-shapes comparison table; graded exercises + ◆ diagnostic. Battery green: 8/8 register/transition/failure IDs (C17, C18, C19, T05, T06, F08, FC3, P2), 6/6 exact URLs register-copied, markers each =1, zero em-dash, zero placeholders. Live probes: CF HTTP analytics + CF logs posts verbatim; Wikipedia C19 verbatim; F08 verbatim; ClickHouse-hosted pages fetch as ~471-char shells (C17-VP, C18), corroborated via search snippets (Bloomberg quote verbatim in snippet; quadrillion scale via news). Record correction: session-11 O2 was over-turned, the Discord blog carries "we need to migrate trillions of messages with no downtime" verbatim (probe context truncation hid it), Ch. 4 C38 bullet now quotes the requirement as stated (ch04 commit f648106), register T07 "no downtime" stands supported (no emendation needed). Grammar fix after first push (missing period, commit c7c98ecf). Chapter commits: 88486734 (first push), c7c98ecf (final). Next: Phase 3 review of Ch. 5, then Ch. 6 |
| 13 | 2026-11-25 | Phase 3 adversarial review of Ch. 5 | DONE | Two-expert review + fresh machine battery green (9/9 register IDs incl. C46, 8/8 corpus/page quote targets, 6/6 exact URLs register-copied, markers each =1, zero em-dash/placeholders; canvas-manuscript parity exact). Definitional checks: P2's registered rule ("split by access pattern, not one flagship product"), fails-when ("semantic translation assumed free") and recorded face (C46) read from the P-index; FC3 ("unprofiled layer: F08") read from ANALYSIS, chapter formulation matches both. Five objections fixed: O1 "MergeTree clone" was an unglossed elaboration not in the survey's wording ("clones"), dropped; O2 "3,000-person physics collaboration" headcount unsupported, removed; O3 P2 block rewritten: register face C46 named, Cloudflare T05/T06 pair reframed as an instance plus a proposed second face for the survey pass, fails-when aligned to the registered wording with C46's savepoint-timeout friction at 92% done as the cautionary template (the "big bang" fails-when was unregistered); O4 C17 lead corrected: the live post shows 6M logs/s belongs to the old pipeline's Kafka tier, "in the later configuration" dropped and the quote re-anchored; O5 strengthening: §3 C17 gained the one-time ETL of over 60 billion rows with consistency checks and the old-pipeline shutdown (verbatim on the live post). Consistency patch: ●○○ worked answer's "the face" aligned to the register (C46). Live probes: CF HTTP anatomy (old pipeline 2014, Kafka tier, RollupDB, Citus workers, 36 CH nodes, ~40 QPS vs 15 rate limits), verified verbatim. One edit-slip caught: none this session. Chapter status: REVIEWED. Next: Ch. 6 |
| 14 | 2026-11-25 | Ch. 6: Graph — three jobs | DONE | Chapter master `manuscript/ch06-graph.md` (~15.4 KB, byte parity with canvas except 6-line front matter): per BOOK-PLAN ("the common denominator is the multi-hop query; the three cases form a maturity ladder from exploration to production ML on graphs"); C20 ICIJ Panama Papers (FP/press; "a network of around 200 journalists in more than 65 countries", 11.5M files, Tika/Solr/Neo4j/Linkurious documented in the ICIJ's own interview; Cabra's "It's magic" quote via Computer Weekly, corroborated live in the CW search snippet), C21 Zurich Insurance (VP PDF fetched live: "500,000 claims", "a million calls" a year, "to make quick decisions"; rule-based stack context; unaudited figures flagged), C22 eBay ShopBot (VP, one interview; "all about the synergy between graphs and machine learning"; read as direction record); maturity-ladder comparison (exploration → acceleration → inference; blast radius and verifiability gradient); graded exercises + ◆ diagnostic. Pattern finding: ANALYSIS cites no C20-C22 pattern and no migration fires in the three cases, so the chapter names the family rule (multi-hop, buy-not-build) + P15 contrast; BOOK-PLAN's P2 cell is flagged in chapter §6 as a spec correction recorded here). Battery green: 5/5 IDs, 4/4 exact URLs register-copied, 10/10 quote targets, markers each =1, zero em-dash/placeholders, zero CJK artifacts (during-typing sed typos caught and fixed pre-push). Live probes: Neo4j ICIJ interview verbatim, Zurich PDF verbatim (6.4k chars), eBay interview verbatim; Computer Weekly page dead fetch (25 chars), Cabra quotes corroborated via search snippets (ZDNet, neo4j news, CW). Mar Cabra's title corrected in a follow-up commit. Chapter commits: 6bec9a83 (first push), f92ffc72 (title fix). Next: Phase 3 review of Ch. 6, then Ch. 7 (Time-series) |
| 15 | 2026-11-25 | Phase 3 adversarial review of Ch. 6 | DONE | Two-expert review + fresh machine battery green (4/4 register IDs, 11/11 verbatim targets, 4/4 exact URLs register-copied, markers each =1, zero em-dash/placeholders; canvas-manuscript parity exact). Five objections fixed: O1 C22's "as a virtual shopping assistant" was a stitched fragment: replaced by the interview's full verbatim framing ("...use Natural Language Understanding to bake machine learning into the graph database that drives eBay's virtual shopping assistant, eBay ShopBot", live-verified); O2 §5's "the vendor's claims about it ('magic')" mislabeled the ICIJ editor's own verdict, reworded; O3 "the consortium later opened parts of the graph data publicly" was not register-sourced, dropped; O4 evidence labels aligned to the register (C20 = FP/VP: speaker first-party, channel vendor's; chapter §cases intro and §3 corrected); O5 the multi-hop quote in the governing idea now carries its attribution ("the survey's characterization"; the sentence lives in the SURVEY comparison paragraph graded as assessment). Live probe: eBay interview full sentence verbatim with its completion recovered (earlier fetches had truncated it mid-word). Chapter status: REVIEWED. Chapter commit 31760765 (equal: true). Next: Ch. 7 |
| 16 | 2026-11-25 | Ch. 7: Time-series — the family both giants built | DONE | Chapter master `manuscript/ch07-time-series.md` (~15.4 KB, byte parity with canvas except 6-line front matter): per BOOK-PLAN ("at giant cardinality, cardinality+downsampling+retention economics aren't solved together by products; both built and open-sourced; below it, the generalist wins (F09)"); C23 Uber M3 (FP; "common solutions like Prometheus and Graphite become difficult to manage and sometimes cease to work" verbatim; ~2,500 queries/s, 8.5B data points/s, ~35 Gbps verbatim; downsampling at collection; ~6.6B series from the press carry, register-recorded), C24 Netflix Atlas (FP; Epic passage verbatim from the atlas-docs overview: "perl CGI scripts, RRDTool logging, and MySQL", ~2M series "regularly failing to keep up"; 1.2B series failover figure verbatim via indexed excerpt, live page now a stub, noted in-chapter; alerting rebuild: "45 minutes late", "by 5 times", streaming eval), F09 NexusTrade counter-case (SR; title-quoted receipt "I didn't last two weeks"; "continuous aggregates and compression" "worked... for a while"; "really *had* time-series collections"; rolled back to Mongo native, cheaper); T17 two-mountains framing (store, then query/alert layer); patterns P15 build-side faces + FC5; two-directions comparison table; graded exercises + ◆ diagnostic. Battery green: 6/6 IDs (C23, C24, F09, T17, P15, FC5), 6/6 exact URLs register-copied, 12/12 verbatim targets, markers each =1, zero em-dash/placeholders, zero CJK. Live probes: both Uber posts verbatim, atlas-docs verbatim, NexusTrade verbatim; Netflix TechBlog URLs dead (142-char Medium shells), quotes corroborated via indexed excerpts and noted in-chapter. Two self-caught fixes pre-push: a guessed quote completion ("over-shadowed... [issues]") replaced with paraphrase; a nonexistent "Chapter 25" cross-pin corrected to Part II. Chapter map Ch. 7 line matched to BOOK-PLAN. Chapter commits: abc43eb0 (first push), 735ff507 (cross-pin fix). Next: Phase 3 review of Ch. 7, then Ch. 8 (NewSQL) |
| 17 | 2026-11-25 | Phase 3 adversarial review of Ch. 7 | DONE | Two-expert review + fresh machine battery green (6/6 IDs, 7/7 exact URLs in register incl. the added Packt press carry, 6 sections, markers each =1, zero em-dash/placeholders; canvas-manuscript parity exact). Open questions resolved: the ~6.6B figure is the press carry's own verbatim wording ("now houses over 6.6 billion time series", Packt, search-snippet-verified; the chapter's "active series" wording dropped); the bracketed-paraphrase device removed: "fell behind" was not verbatim ("falling behind" is) and "reach[ing] engineers 45 minutes late" replaced by the full verbatim "critical application health alerts reached engineers 45 minutes late" (recovered from the indexed excerpt of the stub-live TechBlog post); the DAG-query-engine detail is the survey's characterization of register T17 (the register row carries no DAG wording), attribution corrected; the "full comparison is Chapter 22's material" pin was wrong (the giants' comparison is §4 of the chapter; Ch. 22 is the playbook): reworded to "the giants' full comparison is §4 below, and the migration-playbook treatment is Chapter 22's material"; FC5's fails-when is a chapter formulation, consistent with Ch. 5's FC3 convention (no fix). Packt URL added to the chapter Sources (byte-matches register). Chapter commit 6d2acee6 (equal: true). Incident at session open: the open-row edit consumed row 16 (anchor matched the row's start); row 16 restored byte-for-byte from the verified fetch (repair commit 42d24c77). Chapter status: REVIEWED. Next: Ch. 8 (NewSQL) |
| 18 | 2026-11-25 | Ch. 8: NewSQL — three triggers, one destination | DONE | Chapter master `manuscript/ch08-newsql.md` (~22.2 KB, canvas rendered): per BOOK-PLAN ("SQL semantics survived every move: the transition is topological, not semantic; build vs. buy across three eras 2012 / 2013-19 / 2022-23"); era-shaped cases: C27 Google F1/Spanner 2012 (FP live-verified: "was resolute in its desire to never do it again", "By 2012... just completed the migration of AdWords frontend traffic", TrueTime; T04's gold standard), C28 Alibaba/Ant OceanBase 2013-19 (FP live: dbdb.io Alipay Oracle exit + MySQL active-standby consistency gap, three principles, TPC-C 2019, external customers 2017; Alibaba Cloud case study 256,000 payments/s, its text renders "0.25.6 million transactions per second", noted; "~10% per-query gap" = SURVEY dossier graded assessment), C25 DoorDash CockroachDB 2022-23 (FP live: "went up to 500GB very quickly", "single PostgreSQL table size is under 500GB", "10X load", facade-first playbook; Cockroach Labs write-up "crash and burn"; T03's three cutover attempts + "literally a lossless cutover, as far as I can tell" + alert-volume decline "despite running dozens more clusters" via The New Stack indexed excerpts, dead-fetch noted in-chapter), C26 Pinterest TiDB 2022-23 (Medium blocked; "picking 10+ datastore technologies" + Spanner "prohibitively high" + Vitess "cross shard queries may not be optimized" via indexed excerpts, tails truncated noted; InfoQ 2026 live: TiDB still in production, "petabyte-scale data and thousands of pipelines"); T03/T04 transitions; patterns P9 (C26 face), P11 (C27/C28 faces), P15 seller's-view reading; three-triggers comparison table; graded exercises + ◆ diagnostic. Battery green: 4 register cases + 2 transitions + 3 patterns, 12/12 exact URLs register-copied, 28/28 quote targets whitespace-normalized-verified, markers each =1, zero em-dash/placeholders, canvas-manuscript parity exact. Two consecutive copy slips around one sentence opener in the C26 paragraph caught by fetch-back reads and fixed (final commit 2cf28014). Chapter commits: 7b25b2d3 (first push), 2cf28014 (final). Next: Phase 3 review of Ch. 8, then Ch. 9 (In-memory) |
| 19 | 2026-11-25 | Phase 3 adversarial review of Ch. 8 | DONE | Two-expert review + fresh machine battery green (23/23 URL occurrences across 12 unique register-copied URLs, 29 quote targets whitespace-normalized-verified, 6 sections, markers each =1, zero em-dash/placeholders; canvas-manuscript parity exact; full fetch-back read). Three fixes: O1 the C27 Demirbas channel label corrected (blog, SR) → (blog, PR): the author is a third-party commentator, not a participant; O2 the P15 seller-side convergence claim downgraded where unsourced: "both converged into products" → the two builds "outgrew their in-house origin", with OceanBase's record (external customers from 2017, commercial + open source, dbdb.io, live-verified) as the register-sourced face and Spanner's managed-product path marked as the study's context/assessment (§4 sourcing note + §6 block); O3 the ~10% per-query assessment pinned to SURVEY dossier 11 for traceability. Register nit noted, no amend: register C26's Vitess wording spells "cross-shard" while the live post has "cross shard"; the chapter quotes the live spelling. Three edit-tool slips this session (a stray "(unused)" insertion, a corrupted new_string in the dossier-pin edit, a spliced "not years of few years of engineering" phrase) all caught by scans/fetch-back reads and repaired pre-close. Chapter commits: 51eb4237 (review fixes), ca8fc165 (final). Chapter status: REVIEWED. Next: Ch. 9 (In-memory) |
| 20 | 2026-11-25 | Ch. 9: In-memory — memcached plus your ops wrapper | DONE | Chapter master `manuscript/ch09-in-memory.md` (~22.5 KB, canvas rendered): per BOOK-PLAN ("nobody runs vanilla memcached at scale; the real-world unit is the hardened fork + proxy; who owns correctness, app vs. infra, is the split"); C29 Netflix EVCache (FP wiki live: "most of the requests are served by the cache", Ketama sharding, zone affinity; 2-9 replicas register-recorded), C30 Facebook Memcache (FP NSDI'13 abstract live: "may lose or evict data without notice", billions req/s, trillions of items; app-owned invalidation per register + survey comparison), C31 Twitter Twemcache (FP post live: 20+ TB, ~2T queries/day, 23M+ QPS, Twemproxy; the post's next-day self-correction of the slab calcification claim noted); R6 extension C57 PhonePe + C60 Flipkart (Aerospike on-prem at Indian scale; PhonePe VP story live: "380 million registered users", "hundreds of Aerospike clusters... three on-premises data centers", "over 160TB per site"; fraud-model FP post live: 2.5B txns/month, 100M in a day Apr 2022, fraud complaints −38%/−50%, P16 caution on vendor-reported figures per ANALYSIS line 67; Flipkart VP live: 50+ use cases, "an aggregate 90 million queries per second across three data centers", 95M TPS press release, "a core engineering team of fewer than ten developers" → P8's strong-scale face, "self-managed clusters into a unified internal service layer"); patterns P1 (discipline reading), P8 (inverted face), P16 caution; T26 contrast preview (Freecharge managed vs PhonePe self-run, Ch. 16/21). Battery green: 5/5 case IDs + P1/P8/P16 + T26, 8/8 exact URLs register-copied, 32/32 quote targets whitespace-normalized-verified, markers each =1, 6 sections, zero em-dash/placeholders, canvas-manuscript parity exact. Live probes: EVCache wiki, NSDI'13 abstract, Twemcache post, PhonePe story + fraud post, Flipkart blog + press release all verbatim; BigDATAwire dead fetch (142 chars, register-recorded, noted in-chapter); one transient fetch-service error retried once successfully. Self-caught fixes pre-push: typos ("wi'th", "women-and-machines" garble, "shows defaults" garble, "on-premis") and one quote-hygiene violation (paraphrase inside quotes in the C30 paragraph, replaced with the verbatim framing); one corrupting edit mistaken (placeholder marker left in the C30 paragraph) caught by read-back and repaired by line surgery. Chapter commits: 5cc317b0 (first push), 7b3ed79d (final). Next: Phase 3 review of Ch. 9, then Ch. 10 (Vector) |
| 21 | 2026-11-25/26 | Ch. 9 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch09-in-memory.md` + fresh battery with 7 live sources re-fetched sequentially (EVCache wiki, NSDI'13 page, Twemcache post, PhonePe story + fraud post, Flipkart blog + press release). Findings fixed: O1 the two C30 contract quotes ("may lose or evict data without notice...", "the semantics of the system as a whole are difficult to state precisely") were misattributed to the authors' abstract: they sit in the conference page's Public Summary by Michael Piatek; §2 now separates the abstract (scale sentence, verbatim) from the Public Summary (contract + its verbatim question "Won't such an imprecise system be incomprehensible to developers and impossible to operate?"), §3 bullet, §5 bullet, §4 and the steelman aligned; O2 EVCache's "survives the loss of an entire zone" claim unsupported by the wiki (its actual factual base: reads local, "the writes are done on both the zones", zone-fallback fetch from the other zone) and the "cache handles staleness via its own replication and invalidation paths" clause unsupported and contradicting §3: both rewritten onto wiki verbatim, EVCache's claim rescoped to redundancy; O3 the 2-9 replicas figure now live-sourced from the wiki verbatim ("Any number of copies of data are supported (some clusters run with 2, others with 9)"), register phrasing noted as summary; O4 P1 label in §5 + the ●○○ worked answer framed as this chapter's discipline reading (registered face stays C10); O5 "P8's rule inverted" reworded to "at strong scale" (matches the P-index face reading in §6); O6 table cells cleaned ("the infrastructure for redundancy, the app for staleness"; "real-time fraud checks" replacing the unsupported "in-transaction checks") plus exercise-hint wording; O7 fresh battery catch: the fraud-complaints quote had silently truncated its parenthetical, restored to full verbatim "(50% in the specific segment of high-value transactions that we are targeting)". Final battery: markers each =1, 6 sections, zero em-dash/placeholders, 8/8 URLs register-copied, 31/31 quote targets verbatim on live pages/corpus (conventional notes: wiki bullet integrated lowercase; SURVEY quote verbatim modulo its *application* emphasis markup); canvas-manuscript parity exact. Incident: this session's first close pushes (claimed 087e4bc8 chapter / a4646441 records) never landed; GitHub verified still at open state ea444543 and the close redone with full verification. Chapter commit: a5b699bd (equal: true, 23,251 bytes on GitHub). Next: Ch. 10 (Vector) |
| 22 | 2026-11-26 | Ch. 10: Vector, where the index lives | DONE | Chapter master `manuscript/ch10-vector.md` (~25.5 KB, canvas rendered): per BOOK-PLAN ("if vectors are a feature, a library keeps ops near zero; if retrieval is the product, an engine earns its keep; the unwind is documented both directions"); placement-axis cases: C32 turbopuffer (FP blog live: Readwise shelving arithmetic "~$5k/month... $20k/month+", $2+/GB 2022 in-memory regime named as the founding cost floor, object-storage + NVMe cache architecture; AI Engineer PR profile: "four trillion documents", "over 25,000 searches per second" Apr 2026 + Anthropic/Atlassian/Cursor/Notion customers, run-rate figure = third-party analyst, kept PR; Latent Space PR interview: Cursor 95% cost cut, vendor-reported, P16 caution stated), C33 Spotify Voyager (FP post live: Annoy 2013 → Voyager 2023 HNSW on hnswlib, "More than 10 times the speed of Annoy", "up to 50% more accuracy", "4 times less memory usage than Annoy", statelessness passage "almost entirely removing the maintenance and cost burden of maintaining a stateful database cluster"; GitHub README FP: "Voyager is used extensively in production at Spotify, and is queried hundreds of millions of times per day"; InfoQ PR "10 years on..." trigger; T18), C34 Confident AI (FP: Pinecone→pgvector, "143% more QPS" with "Data taken from Supabase" marked, "PGVector is Not Perfect Either" honesty section, $160/mo p1.x2 at ~60 QPS 0.99; post date not verifiable from the live page fetch (sidebar dates only), so no date is asserted for this source in the chapter), C35 Pinecone counter-flow (VP Apr 2024 post by three of its engineers: "people have come to Pinecone after trying and failing with pgvector", light-workload cost model "on average, 10 queries per minute", "Pinecone Serverless is cheaper for the four tested datasets", 1.1x-2.2x / 1.5x-2.9x vendor-estimated; JCG PR press carry: 40-60% cost reductions at 10-100M vectors; T20 both directions + W1 verdict: no first-party 100M+ migration either way, watch stays open). Patterns: ANALYSIS records no C32-C35 rows, so §6 uses the Ch. 6 convention (family rule "where the index lives" + P16 caution side + W1 watch state). Battery green: 9/9 exact URLs register-copied, 30/30 quote targets (25 verbatim, 5 words-verbatim modulo the sources' markdown bold markup, noted), markers each =1, 6 sections, zero em-dash/placeholders, canvas-manuscript parity exact. Live probes: all 9 register sources fetched live sequentially; Latent Space fetched at exactly the 32,793-char cap. Self-caught fixes pre-push: CJK artifact in the §4 ops-burden cell removed ("absorbed by the existing Postgres ops"), one register paraphrase kept out of quotation marks with attribution. Chapter commit: 685ab953 (equal: true, 25,537 bytes on GitHub). Next: Phase 3 review of Ch. 10, then Ch. 11 (the transition matrix) |
| 23 | 2026-11-26 | Ch. 10 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch10-vector.md` (chapter commit 685ab953) + fresh battery with all 9 register sources re-fetched sequentially (all succeeded, one program total). Sourcing checks all clean: the turbopuffer blog header "Simon Hørup Eskildsen (Co-founder & CEO)" and "Updated: March 05, 2026" verbatim (chapter's title + date supported); the AI Engineer run-rate figure is verbatim "Sacra estimated its annualized revenue run rate at $100 million in March 2026" (third-party analyst, chapter's PR-level handling exact); the Pinecone post byline "Dave Rigby, Janum Shah, Ram Sriharsha Apr 17, 2024" verbatim ("April 2024, by three of its engineers" supported); "Readwise Reader (read-it-later app)" launch verbatim on the turbopuffer blog; the C34 143% sentence confirmed inside the post's own hedging clause ("there are benchmarks that shows...") — the chapter already frames it as cited-benchmark, no change; W1 wording matches the register's watch (paraphrase of "no first-person 100M+ migration either direction"); the "zero-new-operations middle" is the chapter's own coinage, not sourced, and not presented as such (no change); the ●●○ "8 queries per second" premise is fiction-by-design and the worked answer directs the cost model to the team's own QPS (no change). Quote battery: 28/28 targets verbatim on live pages (23 exact after whitespace+bold normalization; 5 resolved as: 4 newer curly-apostrophe variants in the sources ("we're", "Cursor's", "pgvector's") and 1 probe typo — all words verbatim; conventional note). Findings fixed (2): O1 §5's C33 parenthetical "(no cross-service filtering story, an in-memory working set)" carried an unsupported feature-absence claim (neither the Spotify post nor the Voyager README mentions filtering): rewritten onto supported ground ("working-set ceiling... nearest-neighbor search in memory is the post's own framing"); O2 §5's "The trillion-document scale" made imprecise against the chapter's own four-trillion figure: corrected to "The four-trillion-document scale". Records correction: row 22's "Jul 2026" date for the C34 post was not verifiable from the live page fetch (the page shows only sidebar article dates); the date is dropped from row 22's notes and no date is asserted in the chapter (which never carried one). Final battery: markers each =1, 6 numbered sections, zero em-dash/placeholders/CJK, 9/9 URLs register-copied, canvas-manuscript parity exact. Chapter commit: 5a9e2d7d (equal: true, 25,691 bytes on GitHub). Next: Ch. 11 (The transition matrix: T01-T30 survey) |
| 24 | 2026-11-26 | Ch. 11: The transition matrix, how to read it | DONE | Chapter master `manuscript/ch11-transition-matrix.md` (~18 KB, canvas rendered): Part II opens per BOOK-PLAN ("which moves have public cases, which don't, and what the gaps mean (survivor bias as a finding)"; patterns P19, P20). §1 what a T-row is (five fields, provenance R1-R6, the managed-vs-self-run third axis, register-summary vs source-quote distinction); §2 the matrix table (30 rows grouped by destination: columnar 6, KV 4 incl. all-DynamoDB, distributed SQL 3, wide-column 5 with 3 engine swaps, singles T12/T22/T24/T25/T26/T27, bidirectional T20; origin census: 9 relational-origin rows; graph on neither side of any row); §3 dense cells (columnar inflow with Uber verbatim "a single ClickHouse node could ingest 300K logs per second, about ten times what a single ES node could achieve" and Zerodha z-connect verbatim "reduced data storage from 20TB to 4TB while storing hundreds of billions of financial records. The query performance has increased 1000x performance in many scenarios", plus the explicit caution that the page's "performance increase topping ~1000%" belongs to the separate Citus refactor row, not T30; KV gravity incl. Zomato verbatim "our billing system's monthly expenses saw a notable 50% reduction due to these changes" = the register's "~50% monthly cost reduction" source sentence; returns with Infisical verbatim "the migration execution turned out smooth with zero data loss"); §4 empty cells (graph band absent per D6 verbatim "found only vendor/marketing material; re-check later", single-occurrence rows, T20's bidirectionality, silence recorded not guessed: D3/D5/D8 fragments verbatim, survivor-bias verdict (assessment)); §5 the two lenses (P19's faces: T03/T07/T19/T23/T27 published mechanics incl. Yelp verbatim staging sequence "switched the write logic to write to MySQL first, and finally (several months later) turned off Postgres writes entirely and cleaned up much of the code we had written"; P20's faces: T12 "deliberately reversible", T13/F09, T05's asterisk "but later billing regression (F08)"; the three-question reading rule); §6 pattern faces, spec state (BOOK-PLAN "T01-T20" cell flagged stale vs chapter map's "T01-T30 survey" per the Ch. 6 convention), forward pins to Chs. 12-16 + W1/W2/W5, part-level verdict; graded exercises (T24 worked example, columnar-capacity plan, reverse migration design, ◆ P20 diagnostic) + 7-URL Sources (all register-copied). Spec note recorded: BOOK-PLAN line 29 says T01-T20 (stale, pre-R6); the PROJECT chapter map ("T01-T30 survey") wins and the chapter is written against it; battery: 30/30 T-IDs cited, 7/7 exact URLs register-copied, 8 source-level quotes live-verified verbatim zomato/yelp/bhoos/infisical/freecharge/uberlog/zconnect(z2), register/STATE/P-index quote fragments byte-verified against the corpus mirrors; markers each =1, 6 numbered sections, zero em-dash/placeholders/CJK/backslashes, canvas-manuscript parity exact. Conventional notes: nested-quote glyph demotion in the P19 fails-when quote (register's inner "..." rendered '...' inside the chapter's quoted span); Zomato's curly apostrophe (system's) rendered straight; z-connect fetch at the 32,793-char cap (target text well inside). Chapter commit: 4e54ac8b (equal: true, 18,188 bytes on GitHub). Next: Phase 3 review of Ch. 11, then Ch. 12 (Relational exits) |
| 25 | 2026-11-26 | Ch. 11 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch11-transition-matrix.md` (chapter commit 4e54ac8b) + fresh battery with the 7 cited sources re-fetchable and all 30 T-IDs + STATE/REGISTER/P-index quote fragments re-verified in one program. Clean findings: the matrix table's groupings and census hold (30/30 T-IDs; 9 relational-origin rows each verified by origin family; 6 columnar-destination rows; singles single); the Zerodha two-figures caution verified exact against the live page (the ~1000% sentence is the Citus refactor row, the 1000x sentence is the T30 CH row); the D6/D3/D5/D8 fragments byte-match STATE; the P19 fails-when fragment matches the P-index modulo the conventional nested-quote glyph demotion ("where migrations die" rendered single inside the chapter's quoted span); the T12 "bidirectional S3 replication" claim is supported by the P-index P14 face "C39 (Magic Pocket bidirectional S3↔Pocket)"; the "most of the pre-R5 rows" mechanics claim is a hedged formulation standing on the register's summary fields (assessment-grade, accepted); the forward pins verified against BOOK-PLAN lines 30-34 and the chapter map (Ch. 12 T01/T02, Ch. 13 P4-P7, Ch. 14 T03/T04, Ch. 15 T07/T08/T16, Ch. 16 T10/T11/T13/T19/T20 + T23-T27; Ch. 21 drivers, Ch. 22 mechanics); the ●●○/●●●/◆ exercise anchors all resolve. Findings fixed (3): O1 §3's "five of the six were added or rewritten in R5 and R6" corrected to "four of the six were added" (STATE records T21 in R5 and T28/T29/T30 in R6 as additions; "rewritten" was unverifiable); O2 §2's columnar movers cell realigned to the rows ("Uber + Zerodha" for T28, which carries both movers); O3 §6's W2 gloss rewritten (Pinterest's move is HBase→TiDB, not "the inverse of T25's Zomato flow"; now "still pending; a TiDB exit is otherwise documented only by T25's Zomato flow"). Final battery: markers each =1, 6 numbered sections, zero em-dash/placeholders/CJK, 30/30 T-IDs cited, 7/7 URLs register-copied, canvas-manuscript parity exact. Chapter commit: 2b5540a0 (equal: true, 18,228 bytes on GitHub). Next: Ch. 12 (Relational exits) |
| 26 | 2026-11-26 | Ch. 12: Relational exits | DONE | Chapter master `manuscript/ch12-relational-exits.md` (~14.4 KB, canvas rendered): per BOOK-PLAN ("the pioneering exits and their honest afterlives: right for their time, and later left behind"; T01, T02; C15, C36, C46; P1, P2, P3, P10). §1 the three pioneering windows (Netflix 2008-2013 with the InfoWorld "single point of failure" + F12 trigger; Twitter 2012-2016 build with the Manhattan firefighting quote verbatim; Amazon announced 2019 with the post's own "wrapped up after several years of work" window + ops-bill trigger quote). §2 side-by-side table (re-platform / build / program). §3 exits with figures: C46 verbatim "We migrated 75 petabytes... Amazon Redshift" + "little or no downtime, and covered 100% of our proprietary systems" + the Financial Ledger line verbatim ("moved 120 TB... cut costs by 70%... all powered by DynamoDB" = register T01's -70%/-40% summary at source) + the aggregate 60%/40%/70% figures + C46's savepoint-mismatch record at ~92% done as P2's fails-when made flesh; C15's SimpleDB stop (P3's face, "Used as a destination rather than a bridge" fails-when verbatim) + InfoWorld's 2013 "essentially eliminating downtime incurred by database schema changes" + current-state 10,000+ instances/6 PB/>1T requests/day; C36's growth clause (two dash-free contiguous fragments: "can continue to grow to new heights in every metric", "without sacrificing cost effectiveness or ease of operations") + the 2016 uniqueness buy-back verbatim (P10). §4 the afterlives: Amazon stayed relational on purpose (the split, not a conversion), Netflix kept Cassandra (T02's afterlife verdict quoted from the register row: "Both right for their time; both later left Cassandra-class ops behind"), Twitter bought consistency back (2016 retrofit selective per-dataset); part verdict (assessment). §5 the four patterns' faces + fails-whens aligned to the P-index (P2 on C46, P3 on C15, P10 on C36, P1 discipline reading with C10 named as the registered face). §6 spec state (BOOK-PLAN inputs verified equal to the chapter map, no flag needed this time) + forward pointers (Ch. 13 the counter-program, Ch. 22 the playbook, the P19 faces' later-movers observation as afterlife evidence) + W3's Twitter/X remainder; graded exercises (ledger split, semantic budget, afterlife accounting, ◆ pattern diagnostic) + 5-URL Sources (all register-copied). Battery: 13/13 source spans verbatim on live pages, 5/5 corpus fragments byte-verified (T02 afterlife, P2/P3/P10 fails-whens, C46 savepoint), 16/16 chapter-side spans normalized-verified, markers each =1, 6 numbered sections, zero em-dash/placeholders/CJK, T01+T02+C10/C15/C36/C46 census green, canvas-manuscript parity exact. Authoring hygiene: no precise Amazon program window published in the completed post (the post says only "several years of work"), so no window is asserted; the pricing-bullets' en-dashes avoided by quoting prose fragments only; a CJK artifact and a quote-drop beyond splice rules caught and fixed pre-push; a garbled Twitter afterlife sentence ("What" lost in a splice) caught in the first push's fetch-back read and repaired (commit 83ef72a0). Chapter commits: 60f9c907 (first push), 83ef72a0 (final, equal: true, 14,359 bytes on GitHub). Next: Phase 3 review of Ch. 12, then Ch. 13 (Scale-out relational done right) |
| 27 | 2026-11-26 | Ch. 12 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch12-relational-exits.md` (chapter commit 83ef72a0) + fresh battery: 16/16 source spans verbatim on the five sources re-fetched live this session (AWS post: the 75 PB/7,500-databases opening, "covered 100% of our proprietary systems", the Financial Ledger line "cut overhead by the same 70%", the 60%/40%/70% aggregates, the ops-bill trigger, "wrapped up after several years of work"; Manhattan 2014: the firefighting sentence, "can continue to grow to new heights in every metric", "without sacrificing cost effectiveness or ease of operations"; Manhattan 2016: "Not all data needs to be strongly consistent", the two-accounts uniqueness passage, "A dataset is analogous to a RDBMS table"; InfoWorld 2013: the "nearly complete" passage plus Cockcroft attribution confirmed in the article, "explains Adrian Cockcroft, cloud architect at Netflix"). Corpus anchors byte-verified against the P-index tables: the P2 fails-when "Semantic translation (savepoints, PL/SQL) is assumed free"; P3's rule "transitional stops can be unreliable at volume" + face "Netflix's SimpleDB stop" + fails-when "Used as a destination rather than a bridge" (all verbatim in PROJECT.md's P-index, the table the chapter's Sources section names; ANALYSIS's P3 fails-when cell is empty, no conflict); P10's fails-when "Uniqueness/billing semantics are quietly load-bearing from day one"; the P19 faces list (C01, C41, T07, C04) exact in §6; REGISTER rows T01 (-70%/-40%), T02 afterlife line, C15 (10,000+ instances/6 PB/>1T requests/day), C36, C46 (savepoint-mismatch timeouts ~92% done Oct 2018), F12 (the "~3 days" DVD line correctly carried as indirect speech, not quoted). Structure green: markers each =1, 6 numbered sections, zero em-dash/placeholders/CJK, 5/5 URLs register-copied. Zero findings; the first zero-fix review in the records; manuscript stands at 83ef72a0. Next: Ch. 13 (Scale-out relational done right) |
| 28 | 2026-11-26 | Ch. 13: Scale-out relational done right | DONE | Chapter master `manuscript/ch13-scale-out-relational.md` (~19.4 KB, canvas rendered): per BOOK-PLAN, the counter-program to the pioneering exits ("six cases... All of them changed the topology instead"): C01 GitHub (2021-23; schema domains + SQL linters verbatim "we group database tables that belong together into schema domains and enforce boundaries between the domains with SQL linters", Vitess "We use its vertical sharding feature to move sets of tables together in production without downtime. To do that, we deploy Vitess' VTGate in our Kubernetes clusters"; two-figures discipline: the MySQL 8.0 post's "We store 300+ TB of data and serve 5.5 million queries per second across 50+ database clusters" vs the partitioning post's "All hosts of these clusters combined answer 1,200,000 queries/s on average (1,125,000 queries/s on replicas, 75,000 queries/s on the primaries)" — different questions, quoted separately), C04 Shopify (since ~2014; pods "each pod consists of its own shard", "`shop_id`... sharding key", moves "entirely online and with virtually zero consumer-facing downtime"), C05 Instagram (2011; shard key encoded into the 64-bit ID itself; Medium dead-fetch, corroborated via search snippets, noted in-chapter), C26 Pinterest precursor (app-managed ID-to-shard mapping; 2022 re-evaluation pinned to Ch. 14), C54 Figma ("Figma's database stack has grown almost 100x since 2020", the 2020/2022 verbatim framing, "Our nine month journey...", shadow "application readiness" framework, colocation quotes ("We picked a colocation strategy that minimized the changes required at the application layer"), PGKeeper sequel "held at above 99.99%... prevented more than 20 incidents... Q4 2025"), C55 Notion ("480 logical shards evenly distributed across 32 physical databases", "Partition block data by workspace ID", dark reads verbatim, "implemented by different people" verification quote, DynamoDB "deemed too risky for our use case" road-not-taken, re-shard "tripling the number of instances in our fleet from 32 to 96 machines"); F10 Slack (the HN-verbatim "The assumption that tenants are perfectly isolated is actually the original sin of early Slack infrastructure that we adopted Vitess to migrate away from."). Patterns: the four properties as the chapter's spine (P4 faces incl. R6 C55, P5 face F10, P6 faces C01+C54, P7 face C04, P19 preview as forward pin), "The seductive wrong key" section on F10/P5; BOOK-PLAN stale-inputs cell flagged in §6 (C47 is Ch. 1 material; C54/C55 predate the cell) per the Ch. 6/11 convention; graded exercises + ◆ diagnostic (P7: C04). Battery: 10 unique URLs register-copied byte-exact, quote battery green (batch 1: 10/10 spans verbatim live incl. both GitHub posts + Shopify; N1/N4 verified modulo the Notion page's own ** bold on the quoted spans; N6/H1 verbatim; F5 via nested-quote demotion, conventional), markers each =1, 6 numbered sections, zero em-dash/en-dash/placeholders/CJK, canvas-manuscript parity exact (md5 0449190c). Sourcing: Medium (C05, C26) dead-fetch confirmed, corroborated via search snippets and noted in-chapter; all other 8 sources fetched live verbatim. Craft notes: the boundary-audit chapter push's result was cut mid-program (one raw-sentinel false miss on a line-wrapped span); the re-push verified clean (commit d94758d6, equal: true, fetch-back md5-matched the disk mirror); one canvas-edit slip (a heading briefly removed during an edit) caught and restored in the same fix pass. Next: Phase 3 review of Ch. 13, then Ch. 14 (The NewSQL absorptions; T03, T04; C25, C26, C27, C28; P9, P11, P15; + T25 Zomato reverse flow, R6) |
| 29 | 2026-11-26 | Ch. 13 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch13-scale-out-relational.md` (chapter commits d94758d6 → c5c93adb → 059d9d30) + fresh battery with the 8 live-fetchable sources re-fetched in batches (both GitHub posts, Shopify, Figma shard + PGKeeper, Notion ×2, HN; Medium C05/C26 dead-fetch as registered, corroborated via search snippets). Quote battery green: the GitHub linters + VTGate spans, the MySQL 8.0 300+TB/5.5M-qps total, Shopify pods + shop_id + pod shard sentences, Figma's 2020/2022 running total + 100x + nine-month subtitle + colocation + shadow-readiness (F5 via the conventional nested-quote demotion), PGKeeper's SLO >99.99% + 20 incidents + Q4 2025, Notion's 480-shards/workspace-ID/dark-reads/different-people/DynamoDB-risky/tripling-32-96 spans, and the HN original-sin sentence — all verbatim at source (N1/N4 modulo the Notion page's own ** bold on the quoted spans). Corpus anchors: ANALYSIS's P4/P5/P6 pattern rows verified (lines 12-15), including its P4 fails-when "the tenant exists but chosen coarse" and P5 fails-when "F10 + Slack's own 3-year correction (P19 discipline applied)" quoted exactly; REGISTER rows C01/C04/C05/C26/C54/C55/C66 re-read; "colos" verbatim in REGISTER C54; BOOK-PLAN's Ch. 13 inputs cell verified exact as quoted in §6. Findings fixed (7): O1 the ANALYSIS-vs-P-index attribution cluster (the parenthetical faces list, P4's coarse-key fails-when, and P5's fails-when are ANALYSIS cells, not the P-index's; five chapter spots realigned, the "ID→shard" arrow kept out by de-quoting the one quoted span); O2 the Shopify framing quote spliced a comma into the source's em dash ("across shards—entirely online"): split into two contiguous verbatim fragments; O3 the §1 early-readings paragraph claimed "Chapter 1 used C01 and C47" for two of the six, but only C01 was read in Ch. 1 (C26 was read in Ch. 8): rewritten with both earlier readings made explicit; O4 the F10 byline upgraded to the page's own record (HN user "kmavm", May 18, 2021, with the comment's verbatim self-statement "I was Chief Architect at Slack from 2016 to 2020"; the real name "Keith Adams" carried with the handle, tie corroborated via an external profile since the HN page shows only the handle — recorded here); O5 the "With more than 25 photos and 90 likes every second" phrase re-attributed from the post title to the post's opening sentence (search-snippet-verified; the title is "Sharding & IDs at Instagram"); O6 the Ch. 21 driver claim tightened to register-rows phrasing ("none of the six register rows records a raw 'the database is slow' driver"); O7 new spec-state divergence recorded in §6: BOOK-PLAN's Ch. 18 row schedules F10 (patterns "FC2, P5") while the chapter map's Ch. 18 line omits F10 (it appears there only in Ch. 20). Clean checks: P-index P6 faces + P7 face C04; the register's P19 faces with ANALYSIS line 27's "3 years" and line 61's R6 C54/C55 verification-independence evidence; the ●●○ arithmetic (32×15=480; 40 and 48 both divide 480) verified; the ◆ answer P7: C04 matches the P-index. Final battery: markers each =1, 6 numbered sections, zero em-dash/placeholders/CJK, 10/10 URLs register-copied byte-exact, canvas-manuscript parity exact (md5 46575d20). Chapter commit: 059d9d30 (equal: true; review fixes in two passes c5c93adb, a8e34b7d). Next: Ch. 14 (The NewSQL absorptions; T03, T04; C25, C26, C27, C28; P9, P11, P15; + T25 Zomato reverse flow, R6) |
| 30 | 2026-11-26 | Ch. 14: The NewSQL absorptions | DONE | Chapter master `manuscript/ch14-newsql-absorptions.md` (~21.3 KB, canvas rendered; chapter commit 5a87137b, equal: true, fetch-back md5-matched the disk mirror and canvas tail 12e29b2d): per BOOK-PLAN row 14 (single idea "the re-check-the-market rule demonstrated chronologically"; T03, T04; C25, C26, C27, C28; P9, P11, P15) plus the chapter map's R6 addition T25 (Zomato reverse flow): the moves themselves, cross-read against Ch. 8's era reading. §1 what an absorption is + the survey's era census (fragments of the comparison paragraph + rule 6 quoted verbatim from SURVEY lines 354/469, dashes avoided by fragment splitting). §2 the four-row moves table (T03 buy, T04 two flows: built F1 by 2012 + bought TiDB 2022, T25 reverse). §3 move mechanics: T03 DoorDash (500GB + single-writer verbatim; facade/dual-write/shadow/flag cutover; live upgrade this session: the Cockroach Labs page fetches, "our main database would crash and burn" and "ensuring easy and lossless reversion in the event something went wrong" verbatim now (a P20 dividend); three-attempts + alert-decline stand on the register row + indexed excerpts per the Ch. 8 handling), T04 Google (sharded-MySQL origin + "resolute in its desire to never do it again" + "to transparently move the entire AdWords stack from MySQL to Spanner" + the By-2012 completion, verbatim; P11's price register-recorded), T04 Pinterest (the 10+ evaluation + rejection rationale via indexed excerpts, dead-fetch noted; InfoQ Oct 2026 verbatim current state; W2 stays open), T25 Zomato (both channels re-fetched live: the expertise-driven TiDB choice, 5→25 nodes, overprovisioned peak days, self-managed "heavy lifting", the playbook-in-reverse mechanics (dual write, replication, synchronization, failover), the adjacency-list redesign, 90% response-time decrease, 8,000 RPM, four times more traffic, the 50% line verbatim; Indian digit grouping "2,00,000 restaurants" noted; co-authorship recorded on both channels). §4 the chronology comparison + T25's terminal-state correction (ANALYSIS's direction row quoted in two fragments split at its em dash). §5 patterns attributed to the ANALYSIS pattern-table cells per the session-29 lesson (P9 face with glyph-demotion note; P11 cells; P15 with OceanBase's "From 2017, OceanBase started to serve for external customers" verbatim and Spanner's product path kept as context per Ch. 8 discipline). §6 spec state: two divergences recorded (BOOK-PLAN's cell omits T25, pre-R6; the chapter map's case list names only C27/C28, with C25/C26 entering as the T-rows' movers) + forward pins (Ch. 15 contrast class, Ch. 16 outflow-cluster division of labor, Ch. 21 driver census, W2). Battery: 10/10 URLs register-copied byte-exact (no dups), 26/26 live source spans verbatim (seven sources re-fetched live: DoorDash, Cockroach Labs, Google Cloud blog, dbdb.io, Alibaba Cloud at the 32,793 cap, InfoQ, Zomato + AWS), 14/14 corpus fragments byte-checked (SURVEY via disk reads; the in-sandbox read cap truncated the 107 KB SURVEY and was routed around; SURVEY rule-6 spans the source's ** bold, conventional), markers each =1, 6 numbered sections, zero em-dash/en-dash/placeholders/CJK, canvas-manuscript parity exact. Chapter status: AUTHORED + AUTHOR-CHECKED. Next: Phase 3 review of Ch. 14, then Ch. 15 (The engine-swap twins; T07, T08, T16; P12) |
| 31 | 2026-11-26 | Ch. 14 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch14-newsql-absorptions.md` (chapter commits 5a87137b → 33621773) + fresh battery with the 8 live-fetchable sources re-fetched (all byte-identical to session 30's fetches; Medium C26 reconfirmed dead at the 142-char block stub; New Stack cookie-walled as registered). Quote battery green: 31/31 targets verbatim at source on the fresh snapshots (DoorDash 500GB/single-writer/double, CRL crash-and-burn + lossless-reversion + losslessly, Google's five spans, InfoQ's two, Zomato's twelve incl. the "Over the years" framing and the full 50% sentence, AWS co-author line, dbdb external-customers line, Alibaba renders-albeit-capped), markers each =1, 6 sections, zero em-dash/en-dash/placeholders/CJK. Corpus anchors: ANALYSIS P9 face cell + counter-face cell, ANALYSIS P11 cells + the direction-finding row (both fragments), P-index P9/P11 fails-whens, SURVEY 354/469 fragments, register T25 fragments — all byte-checked. Findings fixed (7): O1 the P9 attribution conflation (the fails-when is the P-index's cell; the counter-face "C09/C36: internal-only builds that never re-ran the evaluation" is ANALYSIS's P9 row's own cell; realigned per the session-29 lesson); O2 the async-patterns claim re-attributed from "the survey's assessment" to ANALYSIS's P11 row ("hidden by async app patterns" verbatim at ANALYSIS line 19); O3 the P11 fails-when explicitly attributed to the P-index; O4 the unverifiable "three years of production billing" replaced with the post's own framing ("Over the years, the scale at which Zomato operates has grown tremendously", verbatim live) after the grep sweep also caught the section-6 part-verdict's "three years after the buyer era opened" (2024 is one to two years after the survey's 2022-23 buyer era, wrong on the chapter's own census): both durations removed; O5 §1's "changes the wire protocol" claim unsupported (and dubious: CockroachDB speaks the PostgreSQL wire protocol) replaced with sourced DoorDash spans (facade service + the deliberate schema redesign "so that we can better leverage the underlying database strengths", verbatim); O6 §2's C26 window cell "announced 2022" fixed to "evaluation 2022 (register row)" (no announcement date verifiable; Medium dead-fetch); O7 §5's P15 "register-sourced face of convergence" tightened to supporting evidence "not one of P15's registered faces" (P15's registered faces are C41/C42, Vitess, C23/C24, vs. C09/C36/C37); plus the §3 Pinterest finalists sentence reworded to the quoted form ("were TiDB, YugabyteDB, and DB-X"). Chapter cleanliness: the ●○○ exercise's "three years" premise is fiction-by-design (scenario, not register fact) and stands. Final battery: markers each =1, 6 sections, zero em-dash/placeholders/CJK, parity exact (md5 43bcd4a9, GitHub = disk = canvas). Chapter commit: 33621773 (equal: true, 21,880 chars normalized). Next: Ch. 15 (The engine-swap twins; T07, T08, T16; C41, C16, C42; P12, P19, P20 per BOOK-PLAN) |
| 32 | 2026-11-26 | Ch. 15: The engine-swap twins | DONE | Chapter master `manuscript/ch15-engine-swap-twins.md` (~21.7 KB, canvas rendered; chapter commit 95567c07, equal: true, 21,628 chars normalized, fetch-back md5 = disk = canvas tail 2658fd4a): per BOOK-PLAN row 15 (single idea "Same protocol, new internals: the lowest-blast-radius move, independently invented three times"; T07, T08, T16; C41, C16, C42; P12, P19, P20), with C38 entering only through T07 (read whole in Ch. 4) and the ANALYSIS-vs-P-index attribution discipline applied from day one. §1 the swap as the smallest move + the P12 enabling condition + the "independently invented three times" census (ANALYSIS's P12 row quoted with the −62.3%/arrow glyphs verbatim). §2 four-row moves table + the driver-column finding (none of the three register rows records a data-model complaint). §3 mechanics: T07 Discord (GC-pauses span, shard-per-core promise, C++ caveat, no-downtime requirement, three months → nine days both estimates, the SQLite-checkpoint migrator sentence, 177→72 fragments split at the em dash, the by-2020 sequencing); C41 Facebook UDB (the by-half objective, space-bound diagnosis, 50%-less-storage, no-app-change + Gap-Lock admission, bidirectional replication, the demote-and-promote rollback sentence, three verification tools incl. the shadow-replay quotes, VLDB's 2017 completion + 62.3% + less-than-half spans with the hyphenation-wrap battery fix); C42 Messenger (the boundary case: cross-product migration, app refactor, MapReduce + double-write via search snippets of the same PDF, fetch-cap truncation noted); T16 Instagram (New Stack cookie-walled as registered, snippet-corroborated fork + Francois Deliege quote, planetcassandra diagnosis 25ms-60ms P99 noted as not-in-register corroboration, the open-source receipt snippet-corroborated and flagged for the survey pass). §4 the shared spine + where the rule breaks (T16 patch-level vs C41 two-year program vs C42 cross-product) + Verdict (assessment). §5 patterns with exact attribution (P-index P12 faces C41/T07/C16; ANALYSIS's four-face cell incl. C42; P19 faces + fails-when split at its dash; P20 faces + ANALYSIS cells). §6 spec state: BOOK-PLAN row 15 vs chapter map's "(P12)" divergence recorded; case-column movers relation stated; forward pins (Ch. 16 round-trip contrast, Ch. 21 drivers, Ch. 22 playbook). Exercises ●○○ (evidence-level reading), ●●○ (enabling-condition diagnosis), ●●● (three verification tools), ◆ (P12 vs protocol-semantic gap). Battery: 6/6 URLs register-copied (no dups), 26/26 live spans verbatim (Discord + InfoQ + both FB posts + VLDB-at-cap-fetched with all targets inside + New Stack dead/cookie-walled with snippet corroboration), 19/19 corpus fragments byte-verified, markers each =1, 6 sections, zero em-dash/en-dash/placeholders/CJK, canvas-manuscript parity exact. Chapter status: AUTHORED + AUTHOR-CHECKED. Next: Phase 3 review of Ch. 15, then Ch. 16 (Returns and round trips; T10, T11, T13, T19, T20 + T23-T27 R6 outflows; C44, C45, F09, F11; P8, P20, FC5 per BOOK-PLAN) |
| 33 | 2026-11-26 | Ch. 15 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch15-engine-swap-twins.md` (chapter commits 95567c07 → f56056b4) + fresh battery: all 6 sources re-fetched fresh (Discord 24,280, InfoQ 15,427, FB intro 15,812, FB migration 13,820 bytes, all byte-identical to session 32's fetches; VLDB + New Stack again at the 32,793 cap). Quote battery: 24/24 big-document live spans verbatim on the fresh snapshots (Discord 11 incl. the GC-pauses, no-downtime, three-months/nine-days, SQLite-checkpoint, 177→72 and by-2020 spans; InfoQ's Rust/SQLite sentence; FB migration 7 incl. Gap Lock, bidirectional replication, demote-and-promote, shadow-replay; FB intro's 50-percent span; VLDB's 4 incl. August 2017 + 62.3% + less-than-half) + 7/7 search-snippet corroborations re-run (C42's four spans, the Deliege fork quote, the 25ms-60ms P99 diagnosis, the open-source receipt); the chapter's three C41 verification-tool characterizations verified supported on the migration page ("row counts and column checksum", the GTID sentence, the shadow-replay quotes). Corpus battery: 19/19 fragments byte-checked (SURVEY line 470 + dossier 18; REGISTER T07/T08/T16/C41 rows; the P-index's P12 rule/faces/fails-when, P19 faces + fails-when, P20 face; ANALYSIS's P12/P19/P20 cells; BOOK-PLAN row 15; the chapter map's "(P12)" fragment). Census: markers each =1, 6 sections, zero em-dash/en-dash/placeholders/CJK, 6/6 URLs register-copied (no dups). Findings fixed (3): O1 §3's parenthetical "(same schema, same replication, same administration tools)" misattributed to the register's C41 row — no corpus file carries that wording (the row's summary is "staged, double-write checks, InnoDB rollback replicas; open-sourced (Percona)") — re-attributed to SURVEY dossier 18's verdict with the verbatim fragment "schema, replication, tooling and application stack unchanged"; O2 §5's ANALYSIS P20 face quote elided ", C41" inside the quotation marks — restored to the cell's full verbatim "C39, C41, T13/F09 (NexusTrade survived because old path intact)"; O3 §6's chapter-map quote rendered the map's em-dash separator as a colon inside quotation marks — re-split so each quoted fragment is contiguous verbatim ("The engine-swap twins" / "T07, T08, T16 (P12)"). Battery incident (harness, not the chapter): the first corpus-fragment pass failed on multibyte glyphs double-encoded in the targets file and on two mis-scoped paths (PROJECT.md at repo root, BOOK-PLAN.md under manuscript/); re-run with inline strings green. Chapter status: REVIEWED. Chapter commit: f56056b4 (equal: true, 21,675 chars normalized; fetch-back md5 = mirror = canvas tail, 987f503c). Next: Ch. 16 (Returns and round trips; T10, T11, T13, T19, T20 + T23-T27 R6 outflows; P8, P20, FC5 per BOOK-PLAN), then its review. |
| 34 | 2026-11-26 | Ch. 16: Returns and round trips | DONE | Chapter master `manuscript/ch16-returns-round-trips.md` (~30.8 KB, canvas rendered; chapter commit fdee66ec, equal: true, 30,787 chars normalized; fetch-back md5 = disk mirror = canvas tail 0601341a): per BOOK-PLAN row 16 (single idea quoted verbatim in §1; T10, T11, T13, T19, T20; C44, C45, F09, F11; P8, P20, FC5) + the chapter map's R6 additions (T23 through T27: T23 inside the RDBMS→RDBMS pair section, T24/T26/T27 as the outflow cluster "the same question answered twice, once in each direction", T25 by pointer per Ch. 14's division of labor). §1 return definition + D3's honesty ("First-party returns exist only from small/mid teams (slice, Infisical); big-tech reversal undocumented" / "likely survivor gap, not absence") + Ch. 2's access-shape seed paid off. §2 moves table: 10 rows / 13 mover-lines with a channel caution column. §3 mechanics: T19 trio (slice Medium dead-fetch snippet-corroborated as registered, title + ACID + open-source + SQL-familiarity spans; Infisical live incl. "north of 50 million secrets daily", the transactions receipt, the zero-data-loss result span, and the register's "One unified SQL+JSONB platform" explicitly kept at register-summary level since the page does not spell it; Voucherify live incl. side-by-side thesis, "triggers in Postgres" + "can have variables supplied" + DMS "marginable", the ~30% figure attributed to the cross-post title as self-reported with the 2021-comment predating note); T10 Mixmax live (page fetches clean now where Ch. 2 saw a thin fetch: 1.5B documents, >200ms queries, indexes outgrew RAM, the week-long 10k-ins/s backfill, the read switch, the em-dash split "reads in Dynamo not only didn't get slower" / "it got faster"; no data-model complaint in the pain list); T11/F11 + T23 (Uber July 26, 2016 by Evan Klitzke: five limitation bullets, the 9.2-bug pair, the scope note and the "has not changed significantly in newer Postgres releases" generalization that aged badly, carried against the register's F11 row and ANALYSIS's "F11: skill justified the move; blog blamed the engine"; Ayende dead-fetch, criticism carried via register/ANALYSIS without direct quotes; Yelp Oct 7, 2024 full playbook span re-verified and ANALYSIS line-62 honest-mirror cells quoted); outflow cluster (Deliveroo sharding-considered-and-rejected spans + the after-commit Kafka rebuilt on "a DynamoDB stream and... an AWS Lambda trigger" + the version-attribute ordering; Freecharge "DynamoDB helped effectively manage traffic spikes while lowering total cost of ownership (TCO)" + the vendor-reported "60% lower cost of ownership" under the P16 caution with the C57 PhonePe contrast; Bhoos lazy per-user "The Lazy Migration Technique" with 20M+ items and the $a$1/$a$2/$a$3 encoded-schema legibility inventory; T20 both ways via Ch. 10 with "Workload-dependent, not directional" + "both directions documented"). §4 returns vs wrong choices with ANALYSIS's P20 face "C39, C41, T13/F09 (NexusTrade survived because old path intact)" + the F11 register row; Verdict (assessment). §5: P8 (P-index rule/faces/fails-when verbatim + ANALYSIS line-62 Yelp cells), P20 (P-index rule + fails-when split at its em dash), FC5 (P-index line + ANALYSIS cell), D3 closing flag. §6 spec state (BOOK-PLAN row 16 vs chapter map divergence recorded per the Ch. 6/11/13/15 convention; T11 placement noted; T25 absent from the plan because Ch. 14 owns it) + forward pins (Ch. 17 opens Part III FC1: F02, F04, F05, F06; Ch. 20 owns F09/F11; Ch. 21 driver census; Ch. 22 playbook). Exercises ●○○ (evidence levels: FP self-reported / VP / VP / FP co-authored channel; P16's fails-when) / ●●○ (T11 vs T23 under P8's fails-when) / ●●● (Voucherify-style return plan) / ◆ (P20 diagnostic on T13, with Uber's attrition contrast). Battery: 14/14 unique URLs register-copied byte-exact (no dups), 68/68 quote targets verbatim on 11 fresh snapshots (normalizers: whitespace, curly apostrophes and quote glyphs → straight, italic/backtick markup stripped, nested-quote demotion, hyphenation wraps; the K15 ch-11 fragment green after the conventional line-wrap normalization), 22/22 corpus fragments (STATE D3; REGISTER T10/T11/T13/T19/T20/T23/T25/T26/T27 + C44/C45/F11; ANALYSIS lines 16/28/35/62; P-index P8/P20 cells + the FC5 line; BOOK-PLAN row 16 single idea; chapter map fragment; ch02/ch11 cross-chapter quotes), markers each =1, 6 numbered sections, zero em/en-dash/placeholders/CJK/double-spaces, canvas parity exact. Session incidents: the earlier open push b2d3eef3 had appended the row-34 line at FILE END instead of the table and was repaired by head/tail splice and re-pushed (dedc2243, equal: true, 34 rows, row 34 directly after row 33); this chapter's file write was cut mid-generation twice (a partial first write and a stray trailing artifact caught by tail reads; completed by full rewrite plus targeted edits, all clean-checked pre-push). Next: Phase 3 review of Ch. 16, then Ch. 17 (Backup failures: the class that kills; F02, F04, F05, F06; FC1, opens Part III) |
| 35 | 2026-11-26 | Ch. 16 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch16-returns-round-trips.md` (chapter commit fdee66ec → a4827b70) + fresh battery: all 11 sources re-fetched fresh (slice Medium dead-fetch 142-char stub + Ayende dead-fetch 142-char block stub as registered; Infisical 14,611, Mixmax 5,518, NexusTrade 16,902, Yelp 12,437, Bhoos 7,461, dev.to cross-post 7,439, Confident AI 9,413, Pinecone 24,507 bytes; Voucherify + Uber at the 32,793 cap; disk-byte counts vs JS lengths per the standing lesson). Quote battery: 62/62 unique spans re-verified verbatim on the fresh snapshots (the 68-probe count in row 34 included 6 retest probes of the same spans; this re-run covers every unique target, and the dev.to cross-post's opening spine was added; normalizers: whitespace, curly quote glyphs → straight, italic/backtick markup stripped, nested-quote demotion, hyphenation wraps). Corpus battery: 33/33 fragments re-green (STATE D3 both fragments; REGISTER C44/C45/F11 + T10/T11/T13/T19 + T20 both fragments + T23 + T25 + T26 both fragments + T27; ANALYSIS lines 16/28/35/62; P-index P8 rule/faces/fails-when + P20 rule + fails-when both clauses + the FC5 line + the chapter-map fragment; BOOK-PLAN row 16's inputs + patterns + idea; ch02 + ch11 cross-chapter quotes). Census green: markers 1/1/1/1, 6 numbered sections, zero em/en-dash/placeholders/CJK/double-spaces, 14/14 URLs register-copied byte-exact (uniq-verified: no duplicates). C57 cross-check: the chapter's PhonePe parenthetical (hundreds of clusters, three data centers) verified against Ch. 9's record. Findings fixed (3, minor): O1 §1's census sentence miscounted ("Four are returns in the strict sense" over list items T19's three movers, T13, T27, which conflates the round trip with the relational returns and miscounts the moves) → corrected to four moves in the strict relational sense (T19's three movers + T27) with T13 named as its own class, "the round trip: out of MongoDB into a purpose-built engine and back into MongoDB two weeks later"; O2 §5's odd metaphor "reversibility as mattress" → "reversibility as a standing option"; O3 §3.2's interpretive aside "any of three answers would have worked" carried an unlabelled assessment → relabelled "(any of several answers)" with an explicit "(assessment)" tag. Canvas rebuilt, parity exact at the revised manuscript. Chapter status: REVIEWED. Chapter commit: a4827b70 (equal: true, 30,940 chars normalized; fetch-back md5 = mirror = canvas tail, c40a6049). Next: Ch. 17 (Backup failures: the class that kills; F02, F04, F05, F06; FC1, opens Part III), then its review. |
| 36 | 2026-11-26 | Ch. 17: Backup failures: the class that kills | DONE | Chapter master `manuscript/ch17-backup-failures.md` (~20 KB, 308 lines, canvas storage-decisions-ch17 rendered, parity md5 73ea4db3). Sources fetched fresh (src_r36_*: GitLab post-mortem 11,788 B, Availability Digest PDF 7,058 B, Sidekick wiki 3,890 B, Gnolia wiki 2,923 B, eSecurity Planet 17,539 B as flagged non-register corroborator; DCK twice, WIRED, Ars Technica dead-fetch 142-158 B, snippet-corroborated). Battery: 29/29 live-source quote targets verbatim after two author-check fixes (GitLab's pg_dump bullet corrected to two contiguous spans, "may be failing because PostgreSQL 9.2 binaries are being run instead of 9.6 binaries" and "omnibus only uses Pg 9.6 if data/PG_VERSION is set to 9.6, but on workers this file does not exist. As a result it defaults to 9.2, failing silently"; Gnolia's tools sentence corrected to "they were limited in how much data they could restore"); corpus fragments green on disk fgrep (SURVEY principles line 19 + failure-modes paragraph 541 + dossiers 24, 26, 27, 28; REGISTER F02/F04/F05/F06 rows; ANALYSIS FC1 cell line 31 + P20 boundary cell line 28; P-index FC1 row; BOOK-PLAN row 17; chapter-map line; dossier-28 fix list corrected from draft "different accounts" to "separate accounts"); census green (markers 1/1/1/1, 6 sections, zero em/en-dash/placeholders/CJK), URL parity 8/8 register byte-exact plus eSecurity Planet flagged. Chapter commit: 24cffa11 (equal: true, 19,937 chars normalized; fetch-back md5 = mirror = canvas tail, 73ea4db3). Next: Phase 3 review of Ch. 17, then Ch. 18. |
| 37 | 2026-11-26 | Ch. 17 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch17-backup-failures.md` (chapter commit 24cffa11) + fresh battery: all 5 live sources re-fetched byte-identical (src_r37_*: GitLab 11,788, Digest PDF 7,058, Sidekick wiki 3,890, Gnolia wiki 2,923, eSecurity Planet 17,539 chars), snippet corroborations re-run green for the 4 dead PR pages (DCK Ma.gnolia's own snippet carries "nearly half a terabyte" + "unable to recover any data from the corrupted hard drive"; Ars title "AWS console breach leads to demise of service with 'proven' backup plan"; WIRED title; DCK Sidekick title). Quote battery: 32/32 spans verbatim (29 original + 3 added in fixes). Corpus battery re-green (SURVEY line 19 + dossiers 24/26/27/28; REGISTER F02/F04/F05/F06 incl. F02's "6h data lost, 18h recovery"; ANALYSIS lines 28/31; P-index FC1 row; BOOK-PLAN row 17; chapter-map line). Census: markers 1/1/1/1, 6 sections, zero em/en-dash/placeholders/CJK/mid-line double-spaces, 8/8 URLs register byte-exact. 4 findings fixed: O1 the restore-duration figure misattributed to the Digest ("Digest-reported") where the PDF carries no restore duration (only "down for about 36 hours") -> re-attributed to the survey dossier's "full service took roughly 18 hours to restore" + the register's 18h recovery, with the Digest excluded; also the §2 F02 cell now carries "(register row)" per the session-31 O6 convention, and the §2 F04 cell dropped its ambiguous "after ~2 weeks" (the tape cell keeps dossier-26 attribution; the outage span stays in §3's wiki quote); O2 the repair narrative doubled one event and asserted "a planned step" unsupported by the post-mortem -> rebuilt on the third incident's own record ("due to the PostgreSQL data directory being present (despite being empty)", "Of around 300 GB only about 4.5 GB is left"), plus §1's "wiped directory" -> "directory removal"; O3 the SURVEY citation label "principles, line 19" -> "Executive summary, principle 10, line 19"; O4 the Code Spaces opening rebuilt on the ESP page's own sequence (DDoS + EC2 control panel access + "already created several backup logins" + "upon seeing us make the attempted recovery of the account...") with the register's AWS-console row noted. Chapter status: REVIEWED. Chapter commit: 3d721878 (equal: true, 20,397 chars normalized; fetch-back md5 = mirror = canvas tail, 192b328f). Next: Ch. 18 (Wrong choice: F01, F03; FC2, plus F10 per BOOK-PLAN's row, the session-29-flagged divergence). |
| 38 | 2026-11-26 | Ch. 18: Distribution's own failure modes | DONE | Chapter master `manuscript/ch18-distribution-failure-modes.md` (~16.5 KB, 254 lines, canvas storage-decisions-ch18 rendered, parity md5 b98d597d). Per BOOK-PLAN row 18: §1 the after-migration warrant (survey's "Unmonitored shard growth (Foursquare) and failover split-brain (GitHub) are categories..." + ANALYSIS FC2 cell + P-index FC2 row) + the F10/P5 plan-vs-map divergence recorded (map line 450 omits F10 and P5; chapter follows the plan, per the session-29 convention); §2 three-row table (2 FP + 1 SR/FP); §3 mechanics: F01 (InfoQ's eleven-hour summary line, the blog's "a disproportionate share of check-ins" + re-index afterlife + "no data was lost" + the 32-of-us coda, High Scalability's 300-bytes/4K-pages page-waste mechanism, the mongodb-user capacity rule, Horowitz's 5% line), F03 (43s/24h11m arithmetic, Orchestrator first-party, the Raft deselection and West-Coast quorum spans, the failing-forward block quote pair, webhooks/Pages blast radius, "no user data was lost" + manual reconciliation, dossier 25's lesson), F10 (Ch. 13 cross-read; the kmavm identity + original-sin span re-verified; Slack Eng's 99% query load + hotspots + unspreadable enterprise load; ANALYSIS's P4 boundary cell); §4 the what-was-unowned comparison + class verdict (assessment); §5 FC2 (P-index + ANALYSIS) and P5 (P-index rule + face + fails-when split at the source's em dash + ANALYSIS's 3-year-correction coupling); §6 spec state (all 7 sources register URLs; mongodb-user + HN at the 32,793 fetch cap with the quoted spans inside) + forward pins (Ch. 19 F07/F08 + FC3/FC4; Ch. 20 F09-F12; Ch. 21 drivers; Ch. 22 partition-drill + per-shard-alarm rungs); exercises ●○○/●●○/●●●/◆. Sources fetched fresh (src_r38_*: InfoQ 24,029, Foursquare blog 4,461, High Scalability 26,577, mongodb-user 32,793 cap, GitHub 19,552, HN 32,793 cap, Slack Eng 22,988 chars). Author-check fixes pre-push: GitHub post byline date corrected (published October 30, 2018, on the October 21 incident), P5 nested-quote demotion ('original sin'), the P-index rule's second clause de-quoted (the P-index quotes only "the tenant is the shard"), a missing close-paren in the ●●● answer, and a stray leading space. Battery: 28/28 quote targets verbatim (one conventional NBSP normalization: InfoQ's source line carries U+A0 inside the move-as-little quote), 16/16 corpus fragments, census green (markers 1/1/1/1, 6 sections, zero em/en-dash/placeholders/CJK/mid-line double-spaces), URL parity 7/7 register byte-exact (6 https + 1 http). Chapter commit: e03f7ce7 (equal: true, 16,507 chars normalized; fetch-back md5 = mirror = canvas tail, b98d597d). Next: Phase 3 review of Ch. 18, then Ch. 19. |
| 39 | 2026-11-26 | Ch. 18 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch18-distribution-failure-modes.md` (chapter commit e03f7ce7) + fresh battery: all 7 sources re-fetched byte-identical to src_r38 (src_r39_*: InfoQ 24,029, Foursquare blog 4,461, High Scalability 26,577, mongodb-user 32,793 cap, GitHub 19,552, HN 32,793 cap, Slack Eng 22,988 chars). Quote battery 29/29 verbatim (28 original targets plus the Horowitz own-words span re-checked on the thread) after two harness-only attribution slips caught and corrected (both "move as little as possible" copies live on InfoQ's Horowitz-notes line and in Horowitz's own thread post; not on the blog — the chapter's "Horowitz's own words on the constraint" attribution holds). Corpus battery 16/16 (SURVEY cross-failure line + dossiers 23/25 both fragments; ANALYSIS FC2 full cell verbatim "FC2 distribution's failure modes: F01 (unwatched shard growth; page-size/doc-size ratio), F03 (split-brain during 43s partition)" + P4 "F10/P5: the tenant exists but chosen coarse" + P5 3-year cell; P-index FC2 row incl. faces F01, F03 + P5 rule/second-clause/face/fails-when fragments; BOOK-PLAN row 18; chapter map, now at line 468, +18 after the session-38 block; REGISTER F01 row). Census green (markers 1/1/1/1, 6 sections, zero em/en-dash/placeholders/CJK/mid-line double-spaces), URL parity 7/7 register byte-exact. Verbatim spot-checks: blog's "For the next hour and a half, until about 12:30pm", the re-index "took about five hours", GitHub "At 22:52 UTC on October 21", byline "October 30, 2018", HN "May 18, 2021", mongodb-user head "posted with Foursquare's permission" + "how 10gen is working", P-index FC2/P5 rows exact. 2 findings fixed: O1 the §2 F10 Year cell "2013-2021" was an unverifiable window (no corpus or source line carries 2013; the HN date is the comment's, not the incident's) -> rebuilt on verbatim anchors as "2017-2020 (3-year correction)" ("Our migration to Vitess began in 2017"; Slack post byline December 1, 2020; ANALYSIS's "3-year correction"); O2 the mongodb-user thread characterization realigned to the thread's own record (the post-mortem was posted by 10gen's Eliot Horowitz "with Foursquare's permission", not "the team's own post-mortem"): §2 -> "posted by 10gen's Eliot Horowitz with Foursquare's permission, quoted directly", §3 -> "the post-mortem 10gen's Eliot Horowitz posted with Foursquare's permission", Sources label -> "FP thread post-mortem, Horowitz/10gen", plus two wrap fixes (the 43s quote rewrapped; no content change). Chapter commits e03f7ce7 -> ab8c80f7 -> 365590a2 (equal: true, 16,680 chars normalized; fetch-back md5 = mirror = canvas tail, 22e8f4f6). Records open: 3a96a1a7 (equal: true, 39 rows). Ch. 18 status: REVIEWED. Next: Ch. 19 (Wrong choice: F07, F08; FC3, FC4). |
| 40 | 2026-12-02 | Ch. 19: Process and verification failures | DONE | Chapter master `manuscript/ch19-process-verification.md` (~16 KB, 253 lines, canvas storage-decisions-ch19 rendered, parity md5 93c2196c). Per BOOK-PLAN row 19: plan and chapter map AGREE exactly (both "F07, F08 (FC3, FC4)"), recorded per the convention. §1 the third failure shape (after Ch. 17's restore class and Ch. 18's distribution modes) + the Ch. 5 teaser contract honored (the diagnosis line quoted there, "The full post-mortem lives in Chapter 19.", full chain here); §2 two-row table (2 FP); §3 mechanics: F07 (AWS's own sequence: the billing-debugging context, "At 9:37AM PST, an authorized S3 team member using an established playbook", "one of the inputs to the command was entered incorrectly and a larger set of servers was removed than intended", the index/placement subsystems quoted whole, "While these subsystems were being restarted, S3 was unable to service requests", 1:54PM recovery with the 4h17m arithmetic = the dossier's "roughly four hours", the blast-radius sentence (S3 console, EC2 launches, EBS from S3 snapshots, Lambda), the SHD-on-S3 dependency verbatim + the Twitter fallback + "changed the SHD administration console to run across multiple AWS regions", the tool remediation ("allowed too much capacity to be removed too quickly" + the floor-check safeguard + the other-tools audit), NPR's press carry (title "Amazon And The $150 Million Typo", the mistyped framing, "about three hours"/"more than four hours", the $150M chain via WSJ and Cyence, the typo-vs-"entered incorrectly" framing gap kept as register-level distinction); F08 (January 2025 migration with Merge-table coexistence verbatim, "Two months later, in late March 2025", bills-don't-go-out stakes, "hundreds of millions of dollars in usage revenue" over "a hundred petabytes of data across a few dozen clusters", the usual-suspects-clean quote, "massive lock contention" + the MergeTreeData mutex span, PR #85535 + "available since ClickHouse version 25.11", dossier 30's exemplary-response framing kept as paraphrase); §4 the trusted-layer comparison + class verdict (assessment) + the four-rungs frontier (restore drills, partition drills, runbook guardrails, post-cutover profiling); §5 FC3 (P-index rule + F08 face + ANALYSIS cell + the C52 ops cousin from ANALYSIS line 51) and FC4 (P-index rule + F07 face + ANALYSIS cell + dossier 29's lesson with both corollaries quoted); §6 spec state (3 register URLs, no non-register sources) + forward pins (Ch. 20 F09-F12; Ch. 21 drivers with F08's driver "none"; Ch. 22 inherits the four rungs); exercises ●○○/●●○/●●●/◆. Sources fetched fresh (src_r40_*: AWS 9,055, NPR 18,903, CF 15,231 chars; all 3 register URLs). Author-check fixes pre-push: the ●●◆ marker typo -> ●●●; the chapter-map quote's em dash split into two contiguous verbatim fragments (session-33 convention); the AWS opening quote restarted at the sentence start with the source's own date sentence verified verbatim ("February 28th, 2017"), §4's date cell restored. Battery: 24/24 live quote targets verbatim (conventional normalization: CF's ** emphasis, italic and `MergeTreeData` markup stripped; one trailing U+A0 NBSP on the usual-suspects line), 12/12 corpus fragments, census green (markers 1/1/1/1, 6 sections, zero em/en-dash/placeholders/CJK/mid-line double-spaces), URL parity 3/3 register byte-exact. Chapter commit: 0d19acda (equal: true, 16,093 chars normalized; fetch-back md5 = mirror = canvas tail, 93c2196c). Records open: 356a63e2 (equal: true, 40 rows). Next: Phase 3 review of Ch. 19, then Ch. 20. |
| 41 | 2026-12-02 | Ch. 19 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch19-process-verification.md` (chapter commit 0d19acda, parity 93c2196c) + fresh battery (all 3 sources re-fetched to src_r41_*, sizes byte-match src_r40): 24/24 quote fragments verbatim, 12/12 corpus fragments, census green, URL parity 3/3 register byte-exact. Definitional checks green (P-index FC3/FC4 rows, ANALYSIS cells + C52 ops cousin, SURVEY dossiers 29/30 + cross-failure section, BOOK-PLAN row 19 idea line, ch05 teaser promise, 9:37AM-1:54PM = 4h17m arithmetic with the rounding visible). Zero findings, no edits; canvas rebuilt at parity. Chapter status: REVIEWED. Next: Ch. 20 (F09-F12; FC5, P8, P20) |
| 42 | 2026-12-02 | Ch. 20: Wrong choices, wrong transitions | DONE | Chapter master `manuscript/ch20-wrong-choices-wrong-transitions.md` (~21.6 KB, 322 lines, canvas storage-decisions-ch20 rendered, parity md5 041da0e3), per BOOK-PLAN row 20 (failures AGREE exactly, both "F09, F10, F11, F12"; the map's line omits the pattern columns, divergence recorded per the Ch. 13/15/18 convention): §1 the decision layer + the survey's principle-7 warrant; §2 four-row table (SR, SR/FP, FP/SR, FP) with mixed-evidence reading; §3 F10 (design-time key, HN chief-architect quotes incl. the Enterprise-Grid continuation, survey's "chosen long before the pain arrives" + "the tenant is the shard", ANALYSIS P5 row, 3-year-correction year cell), F11 (extends Ch. 16 with the scope note's double generalization incl. the Postgres-8.3 backward clause, register F11 row, Ayende carried at register/ANALYSIS level, the P8 Yelp-mirror cell, dossier-14 verdict), F09 (premise + title + two-week exit + $590 avoided + compression nightmare + tuple-decompression error + aggregates verdict with the author's own added scoping note noted as a post-publication edit + lesson sentence + Mongo-native discovery), F12 (register-level melt-down record with the SlideShare dead-fetch marked; InfoWorld live: Cockcroft SPOF/datacenter/put-everything/break-at-different-times spans + Kalantzis choice sentence with ellipsis verbatim + 2007 launch frame); §4 shared property + species table + verdict (assessment) + the reversibility cross-failure line; §5 FC5, P8, P20 with exact attribution (P20's fails-when split at its dash); §6 spec state + forward pins (Ch. 21 census, F08's "none", Ch. 22's P20 gate). Sources fetched fresh (src_r42_*: all 7 register URLs; NexusTrade 16,902, HN 32,793 cap, Slack Eng 22,988, Uber 32,793 cap, Ayende 142-char + SlideShare 410-char registered dead stubs, InfoWorld 6,116). Battery: 30/30 quote fragments verbatim (12 source + 18 corpus; 8 harness narrative artifacts inspected clean; fi-ligature normalization), census green (markers 1/1/1/1, 6 sections, zero em/en-dash/placeholders/CJK/mid-line double-spaces), URL parity 7/7 register byte-exact (dedup). Author-check fixes pre-push: two hyphen-at-line-end wraps de-wrapped; the §6 F09 driver phrasing tightened to register anchors. Chapter push: equal: true, fetch-back md5 = mirror = canvas tail 041da0e3. Chapter status: AUTHORED + AUTHOR-CHECKED. Next: Phase 3 review of Ch. 20, then Ch. 21 (driver census) |
| 43 | 2026-12-02 | Ch. 20 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch20-wrong-choices-wrong-transitions.md` (chapter commits c335fa6e -> 06f7023b) + fresh battery (all 7 sources re-fetched to src_r43_*, sizes byte-match src_r42: NexusTrade 16,902, HN 32,793 cap, Slack Eng 22,988, Uber 32,793 cap, Ayende 142, SlideShare 410, InfoWorld 6,116; session-42 push_stage pruned at the session boundary, recreated at open): 31/31 quote fragments verbatim (8 harness narrative artifacts inspected clean), census green, URL parity 7/7 register byte-exact (dedup). Definitional checks green (P-index FC5/P8/P20 rows, ANALYSIS FC5/P5/P8/P20 rows, SURVEY principle 7 + dossiers 3/5/14/31 + cross-failure line, BOOK-PLAN row 20 idea line, register F09-F12 rows with both dead-fetch carries marked). 3 findings fixed: O1 the F09 scoping-note "post-publication edit" timing claim was unverifiable (the live page declares no edit), rebuilt as "in the same paragraph as that verdict ... a caveat the register's summary does not include"; O2 the F11 "this session's fetch shows" phrasing tightened to "the sentence, quoted whole, is a double generalization"; O3 the ◆ answer's "the register files as a repair" re-anchored to the register's own T23 row ("the honest mirror of T11/F11"). Chapter 06f7023b (equal: true; parity 3fde093f, fetch-back = mirror = canvas tail; canvas rebuilt). Chapter status: REVIEWED. Next: Ch. 21 (driver census) |
| 44 | 2026-12-02 | Ch. 21: The five real drivers | DONE | Authoring per BOOK-PLAN row 21 (title + scope AGREE; map adds "(cross-case analysis)"; the plan's empty pattern cell recorded per the Ch. 11 empty-cells convention; inputs "All drivers across corpus"). 4 sources fetched fresh to src_r44_* (Twitter 20,928, Discord 24,280, Dropbox 22,112, InfoWorld 6,116): §1 Part IV context + survey principle 1 + the two namings of driver 4; §2 census table (21 survey-table rows -> 4 AVAIL / 4 OPS / 3 COST / 4 CORRECTNESS / 4 SKILL + 2 residual/mixed, mapping judgments recorded, agrees with ANALYSIS faces); §3 five drivers with SRC-verified direct quotes (Twitter firefighting, Discord GC, Dropbox capability + sharded-cluster spans, InfoWorld Cockcroft SPOF); §4 three regularities + verdict (assessment) + honesty note; §5 failure rows' drivers (F08 "none" pin, F09-F12 faces); §6 spec state + forward pins (Ch. 22 playbook, Ch. 23 seven rules); exercises ●○○/●●○/●●●/◆. Battery: 71/71 quote fragments verbatim (8 SRC + 62 COR + 1 PROJECT map-line fragment) under a CORRECTED newline-inclusive extractor: the session 41-43 extractor excluded newlines and silently skipped multi-line quoted spans; re-runs gave ch19 = 44/44 (session-41 claims stand) and surfaced ch20's one real miss. Census green (markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line double-space), URL parity 4/4 register byte-exact (dedup). Author-check fixes pre-push: license-renewal quote rewrapped (parenthetical moved outside the quotation marks, the survey's annotation), ●●○ exercise de-quoted, §4 third-regularity paragraph rebuilt from the survey's em-dashed sentence split into contiguous fragments. Ch. 20 consistency patch pushed same session: the data-center quote keeps the source comma ("keep growing," Cockcroft says); ch20 re-batteried 74/74 real fragments pass (38 SRC + 36 COR; 6 remaining flags all narrative-between-quotes artifacts inspected clean), 21,608 B. Chapter commits: ch20 patch 8f5f1788, ch21 dae25474 (both equal: true, fetch-back = mirror = canvas tail; ch20 parity e24fb0e8, ch21 parity 0c4d8a6b; canvases ch20 + ch21 rebuilt at parity). Chapter status: AUTHORED + AUTHOR-CHECKED. HARNESS LESSON: quote-extraction regex must be newline-inclusive; session 41-43 batteries under-counted but re-verification passed. Next: Phase 3 review of Ch. 21 |
| 45 | 2026-12-02 | Ch. 21 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch21-five-real-drivers.md` (chapter dae25474, parity 0c4d8a6b) + fresh battery: all 4 sources re-fetched to src_r45_* (char-match src_r44 exactly: Twitter 20,928, Discord 24,280, Dropbox 22,112, InfoWorld 6,116; session-44 push_stage pruned at the session boundary, recreated at open). Battery under the corrected newline-inclusive extractor: 81 raw fragments (session 44's classified 71 + the census table's short cell quotes + the two escaped-nested-quote splits), 79 verified verbatim (8 SRC spans on the fresh fetches incl. the 362-char Twitter firefighting span, the Discord GC span, both Dropbox spans, both InfoWorld Cockcroft spans; the rest on the corpus files: SURVEY Case index + cross-case section + regularities + honesty bullets, ANALYSIS driver synthesis + F10-adjacent cell, REGISTER case rows + F12/T23 driver cells, BOOK-PLAN row 21, P-index/chapter map) + 2 harness artifacts (the backslash-escaped nested quotes, consistent with ch20's 18 escapes), zero real fails. Census green (markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line double-space), URL parity 4/4 register byte-exact. Definitional checks: census mapping verified row by row against the survey Case index (21 rows -> 4 AVAIL / 4 OPS / 3 COST / 4 CORRECTNESS / 4 SKILL + 2 residual, counts exact); the three recorded judgments verified (Alibaba dual at SURVEY lines 337-338, LinkedIn in no ANALYSIS driver cell, YouTube absent from all five narrative company lists with only the Case-index "write scale"); ANALYSIS face agreement exact (C10/C15/C04/C01, C36/C38/C26/C40, C41/C39/C46/C28, C27/C28/C36 F10-adjacent, C05/C37/C02/C03); the two namings verified (survey principle 1 "transactional guarantees" vs "correctness requirements" in the cross-case titles, ANALYSIS, BOOK-PLAN); F08's "none" pin consistent with Ch. 19 §6's forward pin; the Dropbox reversibility sentence correctly carried at survey level with the register's DCD-cited record noted; verdict (assessment) present in §4; §6 spec state verified (title AGREE, map's "(cross-case analysis)" addition recorded, BOOK-PLAN pattern cell empty per the Ch. 11 empty-cells convention, inputs "All drivers across corpus"). ZERO findings, no edits; the first zero-fix review since Ch. 12 (session 27). Manuscript stands at dae25474 / parity 0c4d8a6b; ch21 canvas at parity. Chapter status: REVIEWED. Next: Ch. 22 (playbook, P19 + P20) |
| 46 | 2026-12-03 | Ch. 22: The migration playbook | DONE | Authoring per BOOK-PLAN row 22 (title + scope AGREE; the plan's Patterns cell EMPTY, recorded per the Ch. 11 empty-cells convention with the map's "(P19 + P20)" governing; inputs "P19, P20 firings"). 8 sources fetched fresh to src_r46_* (Yelp 12,448, Discord 24,280 byte-match src_r45, Notion sharding 17,443, Notion re-shard 15,930, Figma 27,738, Shopify 18,259, DoorDash careers 19,128, Voucherify 32,793 cap); the Cockroach Labs page that carried "lossless reversion" in session 30 returned a 142-char dead stub, so that word is carried at register level with the drift noted in §6. §1 Part IV context + the survey's line-344 regularity ("the same playbook in five dialects") + the four Part III rung pins honored; §2 five-stage table (dual-write / backfill / shadow-read diff / incremental cutover / rollback kept warm) with registered faces per stage, no single-face stage, families and directions spanned, F09/T13 as the warm-rollback's cautionary proof; §3 stage mechanics with SRC-verified quotes (Discord dual-write + SQLite-checkpointed Rust migrator + "nine days!", DoorDash milestone list + "Execute dual read and dual write during migration" caption, Voucherify side-by-side summary + "Applying transform triggers" + "Running Amazon Database Migration Service scripts", survey dossier 5's read-diffing carry + "Vitess now serves 99% of Slack's query load", Notion dark reading + discrepancy logging + latency cost + the verification-independence rule with its stated reason, Figma's predictive shadow framework, Shopify's per-shop moves as two contiguous fragments split at the source em dash, Yelp's reads-writes-cleanup full span, Notion re-shard pooler redirect, Dropbox C39/T12 register carries + the survey's reversibility line, C41 dossier 18 + ANALYSIS P20 cell, P-index P20 faces); §4 the skipped-steps equation (ANALYSIS P19 fails-when verbatim) + the survey's budget line split at its em dash + the Part III catalogue + the rungs table + the Ch. 20 P20 gate with its fails-when split at the dash + Verdict (assessment); §5 P19 (P-index rule + faces + fails-when "Any step skipped" + "especially the diff/verification tooling" + the survey's 'where migrations die' demoted; ANALYSIS P19 row verbatim + the R6 additions with "first-party evidence that verification independence is a real step, not paranoia") and P20 (P-index day-60 rule + ANALYSIS face cell + F06 fails-when + the survey's cross-failure warrant); §6 spec state + forward pins (Ch. 23 seven rules, appendices); exercises ●○○/●●○/●●○ answer de-quoted/●●●/◆ (day-60 test diagnostic). Battery: 51/51 quote fragments verbatim (18 SRC on the fresh fetches + 30 COR on SURVEY/ANALYSIS/REGISTER/P-index/ch17-ch21 + the chapter-map "(P19 + P20)" line, the BOOK-PLAN inputs cell, and ch14's session-30 "lossless reversion" span as records carries), census green (markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line double-space), URL parity 8/8 register byte-exact (dedup). Author-check fixes pre-push: two hyphen-at-line-end wraps de-wrapped (tool-automated, per-tenant), a second ◆ glyph in §6 narrative removed (marker census restored to 1). Chapter commit: fetch-back equal: true, 16,996 chars; parity md5 5420a8d3, fetch-back = mirror = canvas tail; canvas storage-decisions-ch22 rebuilt at parity. Chapter status: AUTHORED + AUTHOR-CHECKED. Next: Phase 3 review of Ch. 22 |
| 47 | 2026-12-03 | Ch. 22 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch22-migration-playbook.md` (authored parity 5420a8d3) + fresh battery: all 8 sources re-fetched to src_r47_* (Yelp 12,448, Discord 24,280, Notion sharding 17,443, Notion re-shard 15,930, Figma 27,738, Shopify 18,259, DoorDash 19,128, Voucherify 32,793 cap; all byte-match src_r46) plus a CRL re-probe that found the page LIVE again (10,426 chars vs the authoring session's 142-char stub) carrying "ensuring easy and lossless reversion in the event something went wrong" verbatim. Battery: 51/51 quote fragments verbatim under the newline-inclusive extractor (20 with SRC hits incl. the CRL span, the rest on SURVEY/ANALYSIS/REGISTER/P-index/BOOK-PLAN/ch14-ch21), census green (markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line double-space), URL parity 8/8 register byte-exact. Definitional checks: the five-stage face table verified row by row against the register (T07/T03/T19 dual-write + backfill via SRC spans; C54 "full logical replication" + the post's own "filtered logical replication" avoidance span; C55 dark reads; T23 reads-first; T27 lazy per-user; C39/T12 reversibility; C41 dossier 18; T13 two-week round trip); the four em-dash splits verified at source (Shopify's "across shards—entirely online" split into two contiguous fragments; SURVEY line 554's budget line; both P-index fails-when dashes); the rung pins verified in ch17 §6 ("first rung"), ch18 §6 ("inherits the partition drill and the per-shard alarms as rungs"), ch19 §6 (the four-rungs list verbatim), ch20 §6 ("is built on P19 and P20" + "reversibility gate"); the survey's cross-failure line's three preserved forms verified; ANALYSIS P19 rows + R6 additions verbatim; P-index P19 faces C01/C41/T07/C04 + P20 faces C39/T13-F09/C41; BOOK-PLAN row 22 idea + inputs + row 23 seven-rules pin verified. 6 findings fixed (extend-never-rewrite): O1 §2's "four database families and three migration directions" had no corpus anchor, rebuilt on register rows (relational in-place C04/C54/C55/T23/C41 through wide-column T07, distributed SQL T03, document/KV returns T19/T27, object storage C39/T12); O2 §3's "InnoDB rollback replicas named by ANALYSIS's P20 cell" -> the P-index's P20 faces cell (ANALYSIS names only C39, C41, T13/F09); O3 the ●○○ answer's "per-tenant online splits" contradicted the survey's channel-ID sharding (per-tenant is the F10 wrong key), rebuilt as "online splits re-sharding messages by channel ID"; O4 the §6 CRL note updated for the live-drift recovery (span now source-verified, authoring-session stub drift noted); O5 §1's "P20 as its guard rail" not anchored in ch11, aligned to ch11's "the two reading lenses"; O6 §5's "the rule's dash" -> "the fails-when's dash" (the dash lives in the fails-when cell). Chapter parity 5420a8d3 -> fa5fceb8 (equal: true, 17,392 chars; fetch-back = mirror = canvas tail; canvas rebuilt). Records: open push d5783914 verified equal: true (fetch-back = mirror 79fdb6ac, 47 rows, 795 lines; the open row's date was mis-set 2026-12-04, corrected to 2026-12-03 IST in this close). Chapter status: REVIEWED. Chs. 1-22 are all authored and reviewed. Next: Ch. 23 (seven rules), then appendices. |
| 48 | 2026-12-03 | Ch. 23: The decision framework | DONE | Authoring per BOOK-PLAN row 23 (title "The decision framework"; idea "Seven rules: start boring; vertical first; natural tenant key; consistency matched to money; ops cost first-class; re-check the market before building; migrate reversibly"; inputs "P-index whole"; the Part IV table has no Patterns column, consistent with rows 21-22). 7 sources fetched fresh to src_r48_* (Stack Overflow/Craver 17,750, GitHub 14,948, Slack 22,988, Twitter 18,967, InfoQ 13,531, Cockroach Labs 10,426 live again, Dropbox 6,498 fetched but not quoted: the chapter Sources list six direct-quote pages). §1 Part IV context + the survey's "A decision framework, distilled from the cases" (SURVEY line 347) + the survivor-shape discipline note; §2 the seven-rule table (Rule | Survey text | Pattern rows | Faces and failures) with two readings (all 20 pattern rows sit in at least one rule's column; two rules carry registered failure faces: F10 rule 3, T13/F09 rule 7; the backup, distribution and process classes enforce from outside the table, which is why Ch. 22's rungs bolt onto rule 7 rather than into it); §3 the rules at the sources with SRC-verified quotes (Craver "SQL Server as our single source of truth." + the CPU-utilization span + P17 + P3's boundary + survey recommendation 1 as the converged-engine default; GitHub's two SQL linters + "In addition to vertical partitioning to move database tables, we also use horizontal partitioning (aka sharding)." + P18's Durable Objects; Slack "Our migration to Vitess began in 2017 and Vitess now serves 99% of our overall query load." + the hotspots bullet + rules 1 and 3 split at the survey dashes + 'only 2 more splits' + 'original sin of early Slack infrastructure'; Twitter's email-uniqueness stake + "As low latency and strong consistency are trade-offs, many of our customers inside the company prefer the flexibility to mix-and-match consistency types." + P10/P11/P1; the Pinterest receipt per the InfoQ report + P9's loop + P15 verbatim; Cockroach Labs "ensuring easy and lossless reversion in the event something went wrong" re-verified live + the day-60 test + F06/T13 carries + survey recommendation 3 as the ops-cost test); §4 how the rules bind each other (rule 4 outranks rule 1; rule 3 guards rule 2; rule 5 tiebreaks 1 against 6; rule 6 disciplines rule 1; rule 7 binds all) + Verdict (assessment); §5 the P-index-whole mapping rule by rule (P1/P10/P11 rule 4 with P1 the boundary; P2/P6/P18 rule 2; P4/P5/P7/P13 rule 3; P8/P16/P12 rule 5 with P12 doubled into rule 6; P9/P15/P14 rule 6 with P14 doubled into rule 7; P17 rule 1; P19/P20 rule 7; no row unused, no rule under two rows) + the five failure classes as the framework's negative space (FC1 rule 7's precondition, FC2 rule 3's cost side, FC3/FC4 rule 5's unlisted line items, FC5 rule 6's sibling) + the Ch. 21 driver census as the rules' inputs; §6 spec state (the survey's full rule texts as governing wording, split at their dashes for rules 1 and 3; the plan's inputs cell read literally in §5; one recorded divergence: the appendix rows still carry pre-R6 scope cells, A stopping at C47/T20 and C at five deferrals and three watch-lists, flagged rather than obeyed; the appendices are the book's final unit and this chapter its last argument) + hand-off to the appendices; exercises ●○○ (read the rule table)/●●○ (apply the framework to a twenty-engineer marketplace)/●●● (survivor-shape critique)/◆ (run the seven rules on the reader's own system, the book's last exercise). Battery: 50/50 quote fragments verbatim (newline-inclusive extractor; 11 with SRC hits on the fresh fetches, the rest on SURVEY/ANALYSIS/REGISTER/P-index/BOOK-PLAN and ch13-ch21), census green (markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line double-space/hyphen-at-line-end), URL parity 6/6 register byte-exact (dedup). Author-check fixes pre-push (10 edits): the P17 phrasing cleaned with the P-index quote properly quoted; the Twitter/Discord test quote rewrapped off the "Twitter/" line end; the CRL drift note rebuilt to point at Ch. 22 §6's note; the "per the InfoQ report" attribution added to the Pinterest receipt; P15's "other face" cleaned to a pure quote; the appendix stale cells reworded away from en-dash-heavy verbatim cells; an unanchored successes-and-failures claim removed; §2's "three rules carry a failure" corrected to two; "seven direct-quote pages" corrected to six; the unanchored driver-complaint claim replaced with the census-backed count (ops burden and cost at scale carry 7 of the census's 21 rows between them). Chapter commit ae4e4dac: fetch-back equal: true, 18,997 chars; parity md5 f91be2a1, fetch-back = mirror = canvas tail; canvas storage-decisions-ch23 rebuilt at parity. Chapter status: AUTHORED + AUTHOR-CHECKED. Next: Phase 3 review of Ch. 23, then the appendices |
| 49 | 2026-12-03 | Ch. 23 Phase 3 adversarial review | DONE | Two-expert review of `manuscript/ch23-decision-framework.md` (authored parity f91be2a1) + fresh battery: all 7 sources re-fetched to src_r49_* (Craver 17,750, GitHub 14,948, Slack 22,988, Twitter 18,967, InfoQ 13,531, CRL 10,426 live, Dropbox probe 6,498; all byte-match src_r48; Dropbox fetched but not quoted). Battery 50/50 quote fragments verbatim (newline-inclusive extractor; the survey's 3x ops-cost test and P9's arrow-loop fragments verified in-sandbox after the bash normalizer mangled the multiplication and arrow glyphs; 11 with SRC hits on the fresh fetches, the rest on the corpus files), census green (markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line double-space/hyphen-at-line-end), URL parity 6/6 register byte-exact. Definitional checks green: the rule table's pattern rows cover all 20 P-rows, no rule under two rows; failure faces exactly F10 (rule 3) and T13/F09 (rule 7); survey anchors (heading L347, rules L349-355, recommendations L553/L555); rule-1 and rule-3 dash splits at source halves; CRL span live; P-index face anchors spot-checked (P4/P5/P7/P13, P10/P11/P1, P12, P17, P18, P20's faces); F06 carry vs register; verdict counts anchored (ch21 census 21 rows, F01-F12); §6 appendix stale flags vs BOOK-PLAN appendix rows (A C01-C47/T01-T20, C D1-D5/W1-W3). 2 findings fixed (extend-never-rewrite): O1 §5's rule-1 account named only P17, omitting P3 (boundary) and P15 (contrast) from §2's rule-1 column and leaving P15's doubling unrecorded; the sentence now carries P3 and P15 with P15's doubling from rule 6 recorded; O2 the ●●○ answer's "twenty engineers is P8's regime" asserted a numeric regime P8 does not define, rephrased to "sits inside P8's territory". Chapter parity f91be2a1 -> 55ddc4b1 (295 lines; fetch-back = mirror = canvas tail; canvas rebuilt). Chapter commit f7113d4b (equal: true, 18,997 chars). Records: open 3709d1fe (equal: true, 49 rows, 896 lines, mirror 80e8e34e); close PROJECT (this commit) / README. Chapter status: REVIEWED. Chs. 1-23 are all authored and reviewed. Next: the appendices, the book's final unit |
| 50 | 2026-12-03 | Appendices: the case register, methodology, open questions | DONE | The book's final unit: one manuscript `manuscript/appendices.md` (321 lines, 27,256 bytes; commit e2544e86, equal: true, fetch-back = mirror 47664ddb; canvas storage-decisions-appendices rebuilt at parity). Appendix A compresses the full register (C01-C66, T01-T30, F01-F12, one row each; no URLs by design: gather-time URLs stay in the register, never reconstructed); Appendix B the evidence ladder (FP/VP/PR/SR from CONVENTIONS.md), the four ladder rules, the register-first gathering method, the six gather rounds R1-R6 (from STATE.md), and the survey's three reading rules with fragments verified verbatim on disk (survivorship bias, availability rhetoric, timing dominates correctness); Appendix C the deferral ledger D1-D8, the watch-list W1-W5, and the survey's five open questions. Spec state: the plan's stale appendix scope cells (A C01-C47/T01-T20/F01-F12; C D1-D5/W1-W3) flagged and corrected in §5, the corpus governs. Battery all in-sandbox (no external pages quoted, so no web fetch round): smoke probe; 121/121 IDs covered exactly once; all 108 C/T/F family and Ev cells match the register exactly; Case/Move cells contained in their register rows; T Move labels match register Move cells; number-subset check: every figure in every gist traced to its source row (register for C/T/F, STATE for D/W), zero invented figures; census green (markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line double-space/hyphen-at-line-end); prose ≤78; §6's ten family-anchor rows verified against the chapter map; exercise anchors (C57/T26 one-decision-two-answers, D3, C44/C45/C65) verified in register and STATE. One harness note: get_file_contents throws on a nonexistent path instead of returning not-found, so the new-file push skipped the sha probe. Records: open 98247204 (50 rows, 933 lines, mirror 7f3f3180). Next: Phase 3 review of the appendices, then the book's close-out protocol |
| 51 | 2026-12-03 | Appendices Phase 3 adversarial review | DONE | Two-expert review of `manuscript/appendices.md` (authored parity 47664ddb) + fresh engine (zero code shared with the authoring battery) with three must-fail self-tests, all required and caught (mutated ID C66→C99 flagged missing, mutated C06 family cell flagged, invented "77% cost cut" figure flagged by the tracer). Clean checks: 121/121 IDs (C01-C66, T01-T30, F01-F12, D1-D8, W1-W5) covered exactly once; all 108 C/T/F family and Ev cells register-exact; Case/Move cells contained in their register rows; every gist figure traced to its source row (register for C/T/F, STATE for D/W); D/W item cells contained in STATE rows (D6/D7 slash-vs-comma punctuation normalized, conventional); census green (markers 1/1/1/1, 6 numbered sections, zero em/en-dash/CJK/placeholder/mid-line double-space/hyphen-at-line-end); prose ≤78; fragments verbatim (survey reading rules, "one decision, two answers", "only 2 more splits", "1000× performance in many scenarios", "purpose-built", "original sin", "quiet return", "Verdict (assessment)" vs CONVENTIONS, D7's restored scope phrase vs STATE); §5 stale-cell quotes vs BOOK-PLAN lines 55/57 (dash-normalized); §6's ten family-anchor rows vs the chapter map; R1-R6 round claims vs STATE (F01-F07, C14-C35, C48-C53, T21-T22, C54-C66, T23-T30, 9 of the report). 2 findings fixed (extend-never-rewrite): O1 D7's item restored the STATE scope word "production"; O2 §1's compression rule corrected to name the corpus row actually checked (register for C/T/F, survey ledger for D/W). Chapter parity 47664ddb → 45630177 (322 lines, 27,176 chars). Chapter commit 459e18ab (equal: true; fetch-back = mirror = canvas tail; canvas rebuilt). Records: open 07a6578d (51 rows, 950 lines, mirror 05ca83fb). Next: the book's close-out protocol |
| 52 | 2026-12-03 | Book close-out protocol (Phase 5) | DONE | Unit census: session-log rows 4-49 = 23 chapters x (authoring + Phase 3 review) pairs, rows 50-51 = appendices authoring + review, rows 1-3 = survey phase, all DONE; no unit outstanding. Manuscript census: 26 files in `manuscript/` (00-front-matter, BOOK-PLAN, ch01-ch23 masters, appendices), every master non-empty (14,380-31,002 bytes for chapters; appendices 27,366; front matter 3,238; BOOK-PLAN 6,480); canvas parity: the platform had re-normalized ch01's canvas (a stripped blank line) and trailing newlines elsewhere (11 canvases EOL-only, ch01 content-level), so all 24 reading canvases were rebuilt from their repo masters (fm head -6 + master) and verified byte-exact, 24/24 OK; repo masters untouched. Errata ledger re-confirmed without folding (grep receipts): ch11 §6's "T01-T20 survey, written when the register held twenty rows"; ch13 §6's inputs cell "stale against the map in two respects: it names C47" + the Ch. 18 F10 divergence; ch15 §6's plan-vs-map pattern-column divergence; ch23 §6 "stale cells are flagged here rather than silently" + appendices §5's two stale-cell flags; Standing to-do 5 (dossier-4 citation, C43/C53 homes) unchanged. Charter fence restated in the close block: session-1 scope gate (4-part, 23-chapter structure + appendices A/B/C; working engineers/architects; depth over executive framing), register-first evidence fence, survey-feeds-book fence, public-record fence with D1-D8/W1-W5 as the recorded unknowns. Front matter noted as the one open presentation item (bootstrap draft v0, not folded). Verdict: THE BOOK IS COMPLETE. Records: open b2b2ac67 (52 rows, 968 lines, mirror 7a373dae) |
## Standing to-do

1. ~~Push bootstrap to GitHub repo~~ (done, session 1).
2. ~~Phase 1 scope gate~~ (PASSED, session 1).
3. ~~Author Ch. 1~~ (DONE, session 4; Phase 3 adversarial review is the next unit).
4. Fold R6 dossiers into `corpus/SURVEY.md` at authoring time (Ch. 1's C56/C61 done as dossiers 22a/22b; the rest pending as their chapters are authored).
5. Planning gaps found in review (session 5): C43 (Durable Objects) and C53 (Fizzy SQLite tenancy) have no chapter home in the chapter map (P18's fails-when is scheduled nowhere); SURVEY dossier 4 still cites the Vitess history page for the first-resharding quote (Percona is the primary; register already amended): fix at the next survey-revision pass or when the owning chapter is assigned.

## Quality checklist (per chapter)

- [ ] Multiple cases compared, not one flagship
- [ ] Every factual claim cites a register URL
- [ ] Hindsight judgements labelled "Verdict (assessment)"
- [ ] Evidence levels stated (FP/VP/PR/SR)
- [ ] The pattern IDs named for each decision discussed
- [ ] Cross-case comparison paragraph per family/move
- [ ] Session log + chapter map updated and pushed (ALWAYS-SYNC)

---

## Working protocol

- One unit (chapter or split part) per working session; split-on-trouble when a
  chapter exceeds system limits — each part closes its own records and pushes.
- **ALWAYS-SYNC**: records and pushes are one unit; the repo is never stale.
- Read `PROJECT.md` and `corpus/STATE.md` first on every resume.
- Conflicts resolve in favor of the repo.
- The survey track feeds the book and never edits it (see `CONVENTIONS.md`).

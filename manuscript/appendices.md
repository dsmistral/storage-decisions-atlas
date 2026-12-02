# Appendices: the register, the method, and the open questions

## 1. Context: what the appendices hold

Twenty-three chapters read the corpus in lecture form: ten families, the
moves between them, the failures, and the synthesis. The appendices are the
reference layer underneath. Appendix A compresses the case register: every
case, transition and failure the book cites, one row each. Appendix B
states the evidence ladder and the gathering method, so a reader can weigh
any row without rereading a chapter. Appendix C lists what the corpus does
not answer: the deferrals, the watch-lists, and the open questions the
survey recorded at gather time.

Two rules govern the compression. First, the gist cells compress the
corpus cells they summarize (the register for cases, transitions and
failures; the survey ledger for deferrals and watch-lists) and add
nothing: every figure in an appendix row was checked, in the authoring
session, against the corpus row it compresses. Second, the appendix
carries no URLs. The register's gather-time URLs are never reconstructed
(Appendix B states the rule), so the appendix points to
`corpus/REGISTER.md` for them rather than risking a mistyped copy.

## 2. Appendix A: the case register

The register holds 66 cases (C01-C66), 30 documented transitions (T01-T30)
and 12 failures (F01-F12). The Ev column carries the evidence level defined
in Appendix B. Family labels are the register's own. Date ranges are
written with plain hyphens here; the register's typographic dashes are a
glyph convention, not a fact.

**C-series: the cases, by family.**

| ID | Case | Family | Gist | Ev |
|---|---|---|---|---|
| C01 | GitHub: domain split + Vitess shards (2021-23) | Relational | 1,200+ MySQL hosts, 300+ TB, 5.5M QPS, 50+ clusters; vertical partitioning first; MySQL 8.0 upgrade under SLO | FP |
| C02 | Stack Overflow: scale-up SQL Server | Relational | ~148M HTTP requests + 334M SQL queries/day on ~10 servers; two SQL masters at 5-10% CPU; no sharding ever | FP |
| C03 | 37signals: one big database | Relational | One database over ten years; joins cheap at small-team scale | FP |
| C04 | Shopify: sharded pods, zero-downtime shop moves | Relational | MySQL sharded by shop_id since ~2014; pods isolate MySQL, Redis, Memcached; whole-shop moves online | FP |
| C05 | Instagram: sharded Postgres, 3 engineers (2011) | Relational | Thousands of logical shards as Postgres schemas; 64-bit IDs encode shard and timestamp; 25 photos/s at decision time | FP |
| C06 | eBay on MongoDB | Document | 170M+ buyers, 1B+ listings, 190 markets; multi-datacenter mission-critical | VP |
| C07 | Stripe document databases | Document | 99.999% uptime with zero-downtime data migrations | FP |
| C08 | EA / Sailthru on MongoDB | Document | EA FIFA Online user and game state; Sailthru 125M docs, 5B messages/mo, 40 TB on 120 nodes | VP |
| C09 | LinkedIn Espresso | Document | Built to merge Oracle features with Voldemort scale; source of truth for hundreds of TB | FP |
| C10 | Amazon Dynamo (2007) | Key-value | Always-writable cart and sessions; app-side conflict resolution; ancestor of Cassandra and DynamoDB | FP |
| C11 | Amazon Financial Ledger on DynamoDB | Key-value | 120 TB off Oracle; latency -40%, cost -70% | FP |
| C12 | Duolingo on DynamoDB | Key-value | 31B items; TTL tuning later cut inter-service traffic >60% | VP/FP |
| C13 | Mixmax: Mongo→DynamoDB | Key-value | Small-team exit from self-run replica sets to managed KV | FP |
| C14 | Apple on Cassandra | Wide-column | 160,000+ instances, 100+ PB, 1,000+ clusters, the largest documented fleet; FoundationDB move press-only (D1) | PR |
| C15 | Netflix on Cassandra | Wide-column | 10,000+ instances, 6 PB, >1T requests/day; Oracle→SimpleDB→Cassandra after the 2008 outage | FP/PR |
| C16 | Instagram "Rocksandra" | Wide-column | RocksDB engine inside Cassandra, same API, for feed scale | PR |
| C17 | Cloudflare on ClickHouse | Columnar | 6M req/s HTTP analytics; logs moved Elasticsearch→smaller ClickHouse cluster; later billing regression (F08) | FP |
| C18 | Bloomberg on ClickHouse | Columnar | On-prem immutable market data; one-person fan-out over 100M securities; ZooKeeper clone stress → Keeper | VP |
| C19 | CERN LHCb on ClickHouse | Columnar | Metadata for 10B events, 1,000+ attributes each | PR |
| C20 | ICIJ Panama Papers on Neo4j | Graph | 11.5M files, hundreds of journalists; graph storage with visual exploration | FP/VP |
| C21 | Zurich Insurance claims fraud on Neo4j | Graph | 500,000 claims/year; investigators see context tabular views could not assemble | VP |
| C22 | eBay ShopBot knowledge graph | Graph | Conversational shopping; NLU and ML run on the graph | VP |
| C23 | Uber M3 | Time-series | Built at a cardinality where Prometheus and Graphite could not follow; downsamples at collect; ~6.6B series reported | FP |
| C24 | Netflix Atlas | Time-series | Replaced Epic, struggling at ~2M series; >1.2B series in failover drills; alerting later rebuilt as streaming eval | FP |
| C25 | DoorDash on CockroachDB | NewSQL | Aurora Postgres single-primary write bottleneck at weekly peaks; 500 GB table guidance; 10× load handled | FP/VP |
| C26 | Pinterest on TiDB | NewSQL | 2022 evaluation of 10+ candidates; deprecated HBase; TiDB confirmed in production Oct 2026 | FP |
| C27 | Google F1 on Spanner (AdWords, 2012) | NewSQL | Sharded MySQL → F1; TrueTime global transactions; latency accepted as the price of correctness | FP |
| C28 | Alibaba/Ant OceanBase (2013-19) | NewSQL | Alipay ledger off Oracle; 256,000 payments/s at 2017 Double 11; TPC-C record 2019; early ~10% per-query gap accepted | FP/PR |
| C29 | Netflix EVCache | In-memory | Zone-aware replicated memcached semantics, 2-9 replicas per cluster | FP |
| C30 | Facebook Memcache | In-memory | The science of the world's largest memcached deployment; app-owned invalidation | FP |
| C31 | Twitter Twemcache | In-memory | Hardened memcached fork; 20+ TB in memory, ~2T queries/day, 30+ services | FP |
| C32 | turbopuffer | Vector | Object-storage-first vector search; 4T docs, 25k+ searches/s (Apr 2026); Cursor −95% cost | FP/VP |
| C33 | Spotify Voyager | Vector | Stateless HNSW library; ~10× faster than Annoy at similar recall; queried hundreds of millions of times a day | FP |
| C34 | Confident AI: Pinecone→pgvector | Vector | Fragmented data sources; measured better accuracy and QPS on the same compute | FP |
| C35 | Pinecone counter-flow (pgvector limits) | Vector | Vendor-documented users arriving after hitting pgvector limits; 40-60% cost cuts cited the other direction | VP/PR |
| C36 | Twitter Manhattan (2012-16) | (KV, built) | Built for millions QPS at low latency; 2016 strong-consistency retrofit for uniqueness | FP |
| C37 | Uber: Postgres 9.2→MySQL + Schemaless (2015) | Relational | Page-level MVCC write amplification claimed; critics: ops inexperience decisive; the arc continued into Docstore (C48) | FP/SR |
| C38 | Discord: Mongo→Cassandra→ScyllaDB (2015-23) | Wide-column | GC pauses forced manual reboots; 177→72 nodes; 3 months→9 days | FP |
| C39 | Dropbox Magic Pocket (2016) | Object storage | S3→own datacenters after 2.5 years building; reversibility first-class; Block Index a giant sharded MySQL | FP |
| C40 | Dropbox Edgestore→Alki→Panda | KV/metadata | Shard-split headroom counted at "only 2 more splits"; Panda made rebalancing and 2PC engine-independent | FP |
| C41 | Facebook InnoDB→MyRocks (UDB, 2016-19) | Relational/LSM | Space-bound on flash; −62.3% instance size, servers under half; staged with double-write checks | FP |
| C42 | Facebook Messenger: HBase→MyRocks | Wide-column→LSM | Motivated by MyRocks success; operating the HBase stack was the burden | FP |
| C43 | Cloudflare SQLite in Durable Objects (2023) | Embedded/relational | Per-object SQLite, single writer, consistency without consensus; essentially zero latency | FP |
| C44 | slice: MongoDB→PostgreSQL (fintech) | Document→relational | ACID for money flows; small-team first-party return | FP |
| C45 | Infisical: MongoDB→PostgreSQL | Document→relational | One unified SQL+JSONB platform; small-team first-party return | FP |
| C46 | Amazon consumer Oracle exit (2019) | Multi | 75 PB, ~7,500 Oracle databases to DynamoDB/Aurora/RDS/Redshift; savepoint-mismatch timeouts at ~92% done | FP/PR |
| C47 | YouTube Vitess (2010) | Relational | Built when app-level sharding plus replicas stopped; now Slack/GitHub/JD.com (35M QPS) | FP |
| C48 | Uber Schemaless → Docstore (2021) | KV → distributed SQL | Evolved into a general-purpose transactional DB with strict serializability at partition level; in production | FP |
| C49 | Netflix CockroachDB as persistence-as-a-service (2023) | NewSQL (portfolio) | CRDB operated alongside Cassandra, PostgreSQL and MySQL; developers choose per workload | VP |
| C50 | 37signals: cloud exit, moving mountains of data off S3 (2026) | Object storage | 5 PB, ~5 billion objects moved off S3 with zero downtime; custom copy-and-reconciliation tooling | FP |
| C51 | Netflix: evolution of Cassandra data movement (2026) | Wide-column (current state) | Cassandra powers Member, Billing, Recommendations, Subscriptions; Casspactor moved ~1,200 jobs/day, ~3 PB, then outgrown | FP |
| C52 | Tinybird: 5 years operating petabyte-scale ClickHouse (2025) | Columnar (operations) | Practitioner lessons: memory-budget tuning, external sorts, cluster operations | FP |
| C53 | 37signals Fizzy: SQLite-per-customer attempted, abandoned pre-launch (2026) | Embedded/relational (tenant) | Global-write replication edge cases; switched to MySQL before launch | FP |
| C54 | Figma: sharded Postgres in place (2024) | Relational | DB stack grew ~100× since 2020; vertical partitions, then 9-month horizontal sharding; PGKeeper later held the SLO >99.99% | FP |
| C55 | Notion: sharded Postgres monolith + zero-downtime re-shard (2021; re-shard later) | Relational | 480 logical shards across 32 physical databases, workspace ID as key; fleet later tripled 32→96 with zero downtime | FP |
| C56 | Zerodha: single-node Postgres at ~trillion-row scale (2023-) | Relational | Self-hosted bare-EC2 Postgres; 20 TB sharded in two hours, zero schema changes; ~7 million ephemeral result tables/day | FP |
| C57 | PhonePe: Aerospike for real-time payments, on-prem (2022-) | In-memory/KV | 380M users, 100M+ daily transactions; hundreds of clusters across three on-prem data centers; fraud model first-party | VP/FP |
| C58 | Zomato billing: TiDB → DynamoDB (2024) | Distributed SQL → managed KV | Billing platform off over-provisioned TiDB; pay-per-use; ~50% monthly cost reduction | FP |
| C59 | Freecharge: identity system Aerospike → DynamoDB | Self-run KV → managed KV | Tokens for every incoming request; traffic spikes at lower TCO; 100M+ users | VP |
| C60 | Flipkart: Aerospike at 90M QPS, on-prem on Kubernetes (2024-25) | In-memory/KV | 50+ use cases; 90M QPS across three data centers; 95M TPS sustained (Nov 2024) | VP |
| C61 | OpenAI: 800M ChatGPT users on unsharded PostgreSQL (Jan 2026) | Relational (counter-example) | One primary + nearly 50 read replicas; reads scaled by replication, not sharding; one SEV-0 in 12 months | FP |
| C62 | Yelp: Postgres → MySQL in place (Oct 2024) | Relational (standardization) | Standardization and team expertise, not engine mechanics; reads first, Postgres writes off months later | FP |
| C63 | Deliveroo: Dispatcher RDS PostgreSQL → DynamoDB | Managed relational → managed KV | Sharding considered and rejected; Kafka publish semantics rebuilt on DynamoDB Streams + Lambda | VP |
| C64 | Bhoos Games: DynamoDB → PostgreSQL (Callbreak Legend) | Managed KV → relational | 20M+ user items; lazy migration, each user's data moves on next connect | FP |
| C65 | Voucherify: MongoDB → Postgres without downtime | Document → relational | Side-by-side sync with gradual validation; triggers + DMS; zero user-visible downtime; ~30% cost cut | FP |
| C66 | Slack: sharded MySQL → Vitess (formalization; see F10) | Relational (scale-out) | Escaped workspace-per-shard hotspotting; re-sharded by channel | FP |

**T-series: the documented transitions.** The Move column is the register's
own label for the direction; the gist compresses its how-it-went cell.

| ID | Move | Gist | Ev |
|---|---|---|---|
| T01 | Relational → key-value | −70% cost, −40% latency; savepoint friction in the wider exit | FP |
| T02 | Relational → wide-column | Both right for their time; both later left Cassandra-class operations behind | FP |
| T03 | Relational → distributed SQL | Three cutover attempts; the final one lossless; alerts fell despite more clusters | FP |
| T04 | Sharded relational → distributed SQL | The gold standard, and the most honest public re-evaluation | FP |
| T05 | Postgres-OLAP → columnar | 6M req/s analytics; exemplary, but a later billing regression (F08) | FP |
| T06 | Search engine → columnar | A much smaller cluster for the same logs | FP |
| T07 | Wide-column → wide-column | 177→72 nodes; 3 months→9 days; no downtime | FP |
| T08 | Wide-column → LSM-under-MySQL | Exemplary | FP |
| T09 | Wide-column → transactional KV | Press-reported since 2015; a direction, not a completed fact | PR |
| T10 | Document → key-value | Clean and well-documented at small scale | FP |
| T11 | RDBMS → RDBMS | Outcome fine; the published justification aged badly | FP/SR |
| T12 | Managed object storage → own | Right at their scale; deliberately reversible | FP |
| T13 | Time-series → back again | Failed in two weeks; reversed; ended cheaper | SR |
| T14 | Vector → object-storage-first vector | −95% cost; feature viability restored | FP/VP |
| T15 | Document → wide-column | Worked six years until GC pain forced the next move | FP |
| T16 | Engine swap inside wide-column | Same-protocol engine transplant | PR |
| T17 | Metrics stack → own TS platform | Both built and open-sourced; both then rebuilt the query and alert layer | FP |
| T18 | ANN library → ANN library | ~10× faster at similar recall; stateless | FP |
| T19 | Document → relational ("quiet return") | First-party but only small/mid teams; big-tech reversal undocumented (D3) | FP |
| T20 | Dedicated vector → engine-embedded | Workload-dependent, not directional; both directions documented | FP/VP |
| T21 | Postgres-based stack → columnar | Vendor-published account of a named mid-size migration | VP |
| T22 | Append-only KV → distributed SQL | The same protocol evolved into a general-purpose transactional DB, in production | FP |
| T23 | RDBMS → RDBMS (standardization) | In-place switch; reads first, Postgres writes off months later | FP |
| T24 | Managed relational → managed KV | Sharding considered and rejected in favor of managed KV | VP |
| T25 | Distributed SQL → managed KV | ~50% monthly cost reduction; NewSQL is not a terminal state | FP |
| T26 | Self-run KV → managed KV | Traffic spikes at lower TCO; one decision, two answers (C57 stays on-prem) | VP |
| T27 | Managed KV → relational | Lazy per-user migration on next connect | FP |
| T28 | Search engine → columnar (logs) | One ClickHouse node ingests ~300K logs/s, ~10× an Elasticsearch node; Zerodha 13 TB → 2.5 TB | FP |
| T29 | PG-Timescale → ClickHouse | Disk ~1 TB → ~120 GB, about a 90% reduction | FP |
| T30 | Postgres → columnar (back-office analytics) | 20 TB → 4 TB; "1000× performance in many scenarios" | FP |

**F-series: the failures.**

| ID | Case | Category | Gist | Ev |
|---|---|---|---|---|
| F01 | Foursquare 2010 | Wrong implementation | 11h outage; unmonitored uneven shard growth; 300-byte documents on 4K pages | FP |
| F02 | GitLab 2017 | Wrong operations | Primary directory deleted; 6h data lost, 18h recovery; backups silently failing for weeks | FP |
| F03 | GitHub Oct 2018 | Wrong failover model | 43s partition → Orchestrator split-brain; 24h11m degraded; fail-forward preserved ~30min of writes | FP |
| F04 | Sidekick/Danger 2009 | Wrong trust | SAN upgrade corrupted data; ~800k users lost data; no verified backup | PR |
| F05 | Ma.gnolia 2009 | Wrong architecture | Total loss; primary and backups gone together | PR |
| F06 | Code Spaces 2014 | Wrong security architecture | Attacker deleted snapshots and backups during recovery; company folded | PR |
| F07 | AWS S3 Feb 2017 | Wrong process controls | Playbook command removed too many servers; ~4h us-east-1 outage; the status page itself on S3 | FP |
| F08 | Cloudflare billing 2025 | Wrong verification layer | Post-migration aggregation slowed; lock contention in the query planner; fixes contributed upstream | FP |
| F09 | NexusTrade 2025 | Wrong transition | Migration on a "purpose-built" assumption; back in two weeks; ended cheaper | SR |
| F10 | Slack workspace-per-shard | Wrong design ("original sin") | Whole-workspace-per-shard assumption; corrected by re-sharding by channel | SR/FP |
| F11 | Uber's published justification | Wrong communication | Engine-mechanics claims later erased by Postgres 10+; the wrong lesson taken for years | FP/SR |
| F12 | Netflix 2008 single Oracle box | Wrong architecture (SPOF) | A replication issue melted the site; ~3 days without shipping; triggered the cloud migration | FP |

## 3. Appendix B: the evidence ladder and the method

Every register row and every manuscript claim carries one evidence level:

| Level | Name | Reading |
|---|---|---|
| FP | First-party | The company documents it itself: engineering blog, paper, official post-mortem, official docs |
| VP | Vendor-published | A vendor publishes a case about a named customer; marketing-adjacent, customer facts vendor-reported |
| PR | Press-reported | Third-party press or analysts; useful for figures and context, weaker for internals |
| SR | Self-report | A participant's personal account; most valuable for failure analysis, but single-voiced |

Four rules bind the ladder. For any contested fact, FP outranks VP, VP
outranks PR, PR outranks SR. When a claim rests on VP, PR or SR, the text
says so. Every hindsight judgement is labelled "Verdict (assessment)",
because assessments are inference from evidence, not sourced fact. Cost and
performance figures that come from the subject company are vendor- or
self-reported and unaudited; the survey's own open-questions list records
that no case publishes a like-for-like TCO. And no URL is ever invented or
reconstructed: URLs are copied exactly from the register, which itself only
contains URLs inspected at gather time.

The gathering method was register-first. An item entered the corpus only
with a case identity, key facts, an evidence level and exact source URLs;
searches ran in batches, results were inspected before registering, and
nothing was registered from memory. An item that could not be sourced well
enough went to the deferral ledger (Appendix C), never silently dropped;
open questions worth re-checking went to the watch-list.

The corpus was gathered in six rounds. R1 collected failure post-mortems
and registered F01-F07. R2 filled the family flagships (C14-C35). R3 closed
transition-matrix gaps, including the first document→relational returns and
the vector unwind in both directions. R4 consolidated everything into the
survey master. R5, a user-directed freshness pass before authoring, added
C48-C53 and T21-T22 and refreshed the watch-list. R6, a verification pass
against a third-party report's case list, added C54-C66 and T23-T30 and
confirmed nine items already in the corpus.

Three reading rules come from the survey and are worth restating.
Survivorship bias: nobody blogs "we migrated and it was fine and boring",
so the loud cases are the extremes, and Stack Overflow and 37signals matter
precisely because they are the silent majority done well. Availability
rhetoric versus reality: "we needed five nines" is often really "our ops
team was drowning", and license renewal was a real driver in the Amazon and
Alibaba Oracle exits. And timing dominates correctness: Google could build
Spanner in 2012; a startup in 2012 could not. Judge each choice against
what was procurable then, not now.

Verdict (assessment): the ladder is the book's most load-bearing
convention, because the corpus it measures is survivor-shaped and partly
promotional. A reader who skips Appendix B will over-trust the VP rows and
under-trust the SR rows, which is exactly backwards for failure analysis.

## 4. Appendix C: open questions, deferrals, watch-lists

The deferral ledger records what the survey could not source well enough.
The rule is that a deferral is never silently dropped and never re-searched
blindly: check the ledger first.

| ID | Item | Why deferred |
|---|---|---|
| D1 | Apple Cassandra→FoundationDB | Press-only since 2015; Apple still ships Cassandra patches; register as a direction, not a completed fact |
| D2 | Large-scale (100M+ vector) first-party unwind of a dedicated vector store | No first-party account found; both directions documented only at small/mid scale |
| D3 | Big-tech document→relational return | First-party returns exist only from small/mid teams; the big-tech reversal is undocumented, likely a survivor gap rather than an absence |
| D4 | Coinbase time-series case | Searched, miss; nothing registerable found |
| D5 | Foursquare venue-db Mongo→Postgres claim | Only weakly sourced; the PG→Mongo direction is the sourced one |
| D6 | First-party production graph case beyond ICIJ, Zurich, ShopBot | Only vendor and marketing material found; graph companies rarely blog first-party |
| D7 | First-party document-family production case beyond Stripe and LinkedIn | Only how-to content and forum threads; eBay remains the strongest (VP) |
| D8 | Razorpay / Swiggy database migrations | No genuine engineering write-ups found; neither company may be cited as a storage-decisions case without a first-party account |

The watch-list records open questions worth re-checking when the market
moves:

| ID | Item | Status |
|---|---|---|
| W1 | pgvector convergence vs dedicated vector stores | Open: no first-person 100M+ migration in either direction |
| W2 | Pinterest TiDB long-term outcome | TiDB confirmed in production (Oct 2026); the long-term verdict is still pending |
| W3 | Post-migration drift (Netflix, Twitter, Uber) | Substantially resolved for Netflix and Uber; the Twitter/X post-2022 state remains unaccounted |
| W4 | Netflix KV abstraction + Docstore trajectories | Both live builds; whether they converge into products is the open test |
| W5 | OpenAI write-scaling trajectory | The single writer cannot scale writes; write-heavy workloads are migrating; watch for updates |

Five open questions come from the survey and outlive it. The figures are
unaudited: cost reductions are vendor-reported and no case publishes a
like-for-like TCO. Architectures drift after their canonical blog post, so
every dossier is dated. Motives are partly undisclosed: license pressure
and vendor rivalry color the public record, and the technical record cannot
be fully separated from the commercial one. The survivor gap overstates the
ease of success-shaped migrations, Oracle exits included, and Amazon's
savepoint timeouts are a rare public crack. And the NewSQL wave is young:
Pinterest's TiDB adoption is the largest public re-evaluation datapoint,
and its long-term outcome is not yet written.

## 5. Spec state: the plan's appendix cells, corrected

The book plan's appendix rows still carry pre-R6 scope cells: Appendix A
"is from `corpus/REGISTER.md` (C01-C47, T01-T20, F01-F12)" and Appendix C
"is from `corpus/STATE.md` (D1-D5, W1-W3)". Both cells predate rounds R5
and R6. This appendix follows the corpus, not the stale cells: A covers the
full C01-C66, T01-T30, F01-F12, and C covers D1-D8 and W1-W5. The
convention is the one chapters 6, 11 and 13 used: flag the stale cell in a
spec-state section, obey the corpus, and let the chapter map govern.

## 6. Cross-references: from register row to chapter

The register's rows do not map one-to-one onto chapters: a row can be read
in several chapters, and the multi-family rows appear wherever their move
is the subject. The stable routing is by series: the family chapters
(Chs. 1-10) read the C-series, the transition chapters (Chs. 11-16) read
the T-series, the failure chapters (Chs. 17-20) read the F-series, and the
synthesis chapters (Chs. 21-23) read all three by cause. The family
chapters' anchor cases, as the chapter map fixes them:

| Chapter | Family | Anchor cases |
|---|---|---|
| Ch. 1 | Relational | C01, C02, C03 (+ C61, C56 as counter-weights) |
| Ch. 2 | Document | C06, C07, C08, C09 |
| Ch. 3 | Key-value | C10, C11, C12, C13 |
| Ch. 4 | Wide-column | C14, C15, C16, C38 |
| Ch. 5 | Columnar | C17, C18, C19 |
| Ch. 6 | Graph | C20, C21, C22 |
| Ch. 7 | Time-series | C23, C24 |
| Ch. 8 | NewSQL | C25, C26, C27, C28 |
| Ch. 9 | In-memory | C29, C30, C31 |
| Ch. 10 | Vector | C32, C33, C34, C35 |

For any row beyond these anchors, the chapter map in `PROJECT.md` is the
index, and the P-index (patterns P1-P20) lives there too. The framework of
Chapter 23 reads the whole P-index; Appendix A is where its case and
failure faces live.

## Exercises

●○○ (read the register). Find the register row that documents the same
workload class run in opposite deployment modes, one on-prem and one
managed, and name the transition that pairs them. (Answer: C57 PhonePe,
Aerospike on-prem for real-time payments, and T26's Freecharge, the same
workload moved to managed KV; the register calls it one decision, two
answers.)

●●○ (apply the ladder). A cost figure appears only in a vendor's case
study about a named customer. What level does it carry, what would upgrade
it, and what must the prose say when the figure is used anyway? (Answer:
VP; it upgrades only if the customer itself publishes the figure
first-party; the prose must state the level and that the figure is
vendor-reported and unaudited.)

●●● (use the ledger). A team at big-tech scale considers a document to
relational return. Which deferral governs the question, and what does the
record actually show? (Answer: D3; the first-party returns on record,
C44, C45 and T19's Voucherify, all come from small or mid teams, so the
big-tech case is undocumented and the absence is most likely a survivor
gap, not evidence that the move fails at scale.)

◆ (diagnostic). Pick any row of Appendix A and ask what its Ev level
forbids you to claim. If the row is PR, the internals are not yours to
assert; if it is SR, the account is single-voiced; if it is VP, the
customer's facts are the vendor's report. If you cannot state the
forbidden claim, you have not read the level.

## Sources

This appendix is a compression of the project's own corpus, verified in
the authoring session: the register (`corpus/REGISTER.md`, 66 cases,
30 transitions, 12 failures), the survey ledger (`corpus/STATE.md`), the
survey master (`corpus/SURVEY.md`, its methodology and open-questions
sections), the conventions (`CONVENTIONS.md`, the evidence ladder) and the
book plan (`manuscript/BOOK-PLAN.md`, the appendix rows). The gather-time
URLs for every row live inline in the register and the survey; they are
never reconstructed. The P-index and the chapter map live in `PROJECT.md`.

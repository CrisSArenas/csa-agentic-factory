# The skills

187 skills in 20 departments. Each one is a kit: a method, reference pages, an example, and sometimes a script or a form.

## 00 Factory floor

| Name | What it does |
|---|---|
| [`board`](departments/00-factory-floor/skills/board/SKILL.md) | Keeps one list of who does what, what waits for what, and what is proven, so that several agents, sessions or days work together without losing anything. |
| [`decision-log`](departments/00-factory-floor/skills/decision-log/SKILL.md) | Writes down choices that are costly to change, with the reason, the facts behind it, the options that lost, and what would change it, so that nobody has to guess or discuss it again. |
| [`delegate`](departments/00-factory-floor/skills/delegate/SKILL.md) | Gives one task to another agent or person with a brief that works without your context, and checks what comes back before believing it. |
| [`divide-work`](departments/00-factory-floor/skills/divide-work/SKILL.md) | Splits work between several agents or people so that nobody waits for or overwrites anyone: what is really separate, which shared parts are agreed first, who owns which files, how many helpers pay off, and in which order the parts are joined. |
| [`handoff`](departments/00-factory-floor/skills/handoff/SKILL.md) | Writes a short note with which another session, agent or person can go on at once: goal, real state with the command that shows it, next step, what failed, open questions. |
| [`interview`](departments/00-factory-floor/skills/interview/SKILL.md) | Finds out what is really wanted before anything is built, with few good questions, each with a suggested answer, and a read-back that the owner confirms. |
| [`learn`](departments/00-factory-floor/skills/learn/SKILL.md) | Turns a mistake, a surprise or a finished job into one change that prevents the next one: by design, types, an automatic check, a test, and only last by a rule in AGENTS.md. |
| [`make-plan`](departments/00-factory-floor/skills/make-plan/SKILL.md) | Turns a clear goal into small ordered tasks, each with an owner, its files, what it needs and a check, with the largest unknown first and a way back. |
| [`run-factory`](departments/00-factory-floor/skills/run-factory/SKILL.md) | Leads several agents through one job from goal to joined, checked result: plan, tasks on the board, the fitting orchestrator, limits, joining, reviews and an honest report, by hand or with the factory tool. |
| [`run-loop`](departments/00-factory-floor/skills/run-loop/SKILL.md) | Lets an agent work in rounds until a command says it is good: building a story, repairing red checks, answering reviews, improving a number or doing upkeep, with limits, a protected check and a result that a person reads. |
| [`spec`](departments/00-factory-floor/skills/spec/SKILL.md) | Writes down what will be true for the user afterwards, with checks that anyone can run, limits, and what is left out, so that someone else can build it without asking. |
| [`start`](departments/00-factory-floor/skills/start/SKILL.md) | Picks the smallest process that fits a request and opens the right skill, playbook, specialist or team. |
| [`wiki`](departments/00-factory-floor/skills/wiki/SKILL.md) | Builds and cares for a small knowledge base in plain files that gets better with each source: originals, short linked pages with sources, an entrance, questions answered from it, and a monthly clean-up. |

## 01 Software

| Name | What it does |
|---|---|
| [`api-design`](departments/01-software/skills/api-design/SKILL.md) | Designs interfaces that others depend on: calls from the user's view, rights, errors, repeats, lists, versions and changes that break nobody, for REST, GraphQL, gRPC, events, webhooks and libraries. |
| [`architecture`](departments/01-software/skills/architecture/SKILL.md) | Decides the shape of a system from needs with numbers: parts, owners of data, borders, what happens on bad days, and which choice can wait. |
| [`browser-check`](departments/01-software/skills/browser-check/SKILL.md) | Opens the running program in a real browser and does what a user would do: whole way, console, network, wrong inputs, double clicks, small screen, keyboard, with pictures as proof. |
| [`build`](departments/01-software/skills/build/SKILL.md) | Builds a clear task in thin working slices: looks at what exists, writes the least code that does it, proves each step, and hands back a change that contains only this task. |
| [`debugging`](departments/01-software/skills/debugging/SKILL.md) | Finds the real cause of a fault before anything is changed: make it repeatable, make it small, ask what changed, write down possible causes and test them one at a time, then repair at the source and lock it with a test. |
| [`frontend`](departments/01-software/skills/frontend/SKILL.md) | Builds screens that people understand at once: one main thing per screen, real words, all states, keyboard and small screens, calm layout with few sizes and colors, forms that forgive. |
| [`refactor`](departments/01-software/skills/refactor/SKILL.md) | Changes the form of code without changing what it does, in small steps that stay green, so that the next change becomes easy. |
| [`test-first`](departments/01-software/skills/test-first/SKILL.md) | Builds behavior in small steps with a test that fails first, then the least code, then tidying, so that each test has proven that it can catch the fault. |

## 02 Data engineering

| Name | What it does |
|---|---|
| [`backfill`](departments/02-data-engineering/skills/backfill/SKILL.md) | Calculates or repairs past data in controlled portions: exact range, saved old state, same code as the daily run, a trial, progress that can stop and continue, load limits, comparison of totals and word to the users. |
| [`build-pipeline`](departments/02-data-engineering/skills/build-pipeline/SKILL.md) | Builds batch data pipelines that can run twice without harm: a promise with freshness and owner, raw data kept, date as an input, whole pieces replaced, checks before publishing, alerts for late and empty loads, recovery. |
| [`data-model`](departments/02-data-engineering/skills/data-model/SKILL.md) | Designs tables that answer real questions: one sentence for what a row is, things and events, keys that are proven, history, shared numbers and plain names, for analytics, warehouses and applications. |
| [`data-privacy`](departments/02-data-engineering/skills/data-privacy/SKILL.md) | Handles personal data with care: finds where it is, asks whether it is needed, hides or groups it, limits who sees it, sets end dates, deletes one person everywhere, and keeps it out of tests, logs and prompts. |
| [`data-quality`](departments/02-data-engineering/skills/data-quality/SKILL.md) | Makes wrong data visible before people decide with it: measures what is normal, writes few checks that matter, stops or warns, gives each alert an owner and a first action, and proves the checks by breaking data on purpose. |
| [`schema-change`](departments/02-data-engineering/skills/schema-change/SKILL.md) | Changes tables that are in use, without downtime: finds every reader, adds first, writes both, fills old rows, moves readers, removes last, with lock checks, a tried way back and proof that nobody uses the old thing. |
| [`sql-tuning`](departments/02-data-engineering/skills/sql-tuning/SKILL.md) | Makes slow or costly queries faster with proof: measured baseline, reading the plan, the largest wrong estimate, less work before more indexes, one change at a time, and a check that the result is still the same. |
| [`streaming`](departments/02-data-engineering/skills/streaming/SKILL.md) | Builds event pipelines that stay right when events come twice, late, in the wrong order or broken: event shape with id and time, keys for order, safe repeats, windows and waiting, side queue, lag alerts and a practised replay. |

## 03 AI engineering

| Name | What it does |
|---|---|
| [`ai-cost`](departments/03-ai-engineering/skills/ai-cost/SKILL.md) | Lowers what an AI feature costs without losing quality: measures by feature, finds the largest part, sends less, reuses the unchanged beginning, limits output and loops, uses batch and smaller settings, and sets limits that stop. |
| [`evals`](departments/03-ai-engineering/skills/evals/SKILL.md) | Measures whether an AI feature is good enough and whether a change really helped: a decision written first, real cases, fitting graders, a baseline, repeated runs, honest error bars and reading the failures. |
| [`experiment-tracking`](departments/03-ai-engineering/skills/experiment-tracking/SKILL.md) | Runs many trials so that something is learned and can be repeated: a question with a limit before each run, one change at a time, fixed data and cases, a record that also holds the failures, a repeat of the winner and a rule for stopping. |
| [`fine-tuning`](departments/03-ai-engineering/skills/fine-tuning/SKILL.md) | Decides whether training a model is worth it and does it properly: a prompt baseline to beat, clean examples with rights, separate test data, small first run, reading real outputs, checks for forgotten abilities, full cost and a plan for the next model. |
| [`model-choice`](departments/03-ai-engineering/skills/model-choice/SKILL.md) | Chooses an AI model by hard rules and your own cases: where data may go, quality limit, waiting time, price for a finished result, and a plan for the day the model is retired. |
| [`output-guardrails`](departments/03-ai-engineering/skills/output-guardrails/SKILL.md) | Puts checks in code between a model's output and the place where it can do harm: form, meaning, rights, safe rendering, allowed actions, human approval, safe failure and review of what was blocked. |
| [`prompt-design`](departments/03-ai-engineering/skills/prompt-design/SKILL.md) | Writes prompts that work reliably in products: examples first, a clear job with reasons, separated input, exact output, a way out when unsure, one change at a time measured on cases, and less text over time. |
| [`rag`](departments/03-ai-engineering/skills/rag/SKILL.md) | Builds systems that find the right text first and then answer from it with sources: real questions, cleaned documents, fitting pieces, keyword and meaning search, re-ranking, honest 'not found', access rights and updates, measured apart for search and answer. |

## 04 AI systems

| Name | What it does |
|---|---|
| [`agent-design`](departments/04-ai-systems/skills/agent-design/SKILL.md) | Designs one agent that finishes a real job: whether an agent is needed at all, the job with examples and refusals, the loop, few tools, instructions, limits in code, proof of its own work, stopping and asking, and a trial in which every step is read. |
| [`agent-memory`](departments/04-ai-systems/skills/agent-memory/SKILL.md) | Decides what an agent remembers between runs, where it lives, who may change it, how it gets old and how it is deleted: short facts with source and date, a small index, checks before writing, correction and protection against planted facts. |
| [`agent-tracing`](departments/04-ai-systems/skills/agent-tracing/SKILL.md) | Makes visible what an agent does: one id through all steps, each model and tool call with time, price, versions and result, without secrets, a readable view of one run, a few daily numbers, alarms and limits that stop. |
| [`context-budget`](departments/04-ai-systems/skills/context-budget/SKILL.md) | Keeps what an agent reads small and useful: measures what fills the window, cuts what is always loaded, keeps large results outside, loads knowledge when needed, and continues long work with notes instead of a full window. |
| [`mcp-server`](departments/04-ai-systems/skills/mcp-server/SKILL.md) | Builds a server for the Model Context Protocol that other agents and apps can use safely: whether it is needed, few good tools, local or HTTP, login and rights for each call, errors a model can act on, tests, limits and versions. |
| [`multi-agent-design`](departments/04-ai-systems/skills/multi-agent-design/SKILL.md) | Decides whether several agents beat one, and designs the team: a reason, a pattern, roles with their own tools and limits, handovers as data, state outside, one place that decides, independent checks, failure of a member and a shared budget. |
| [`tool-design`](departments/04-ai-systems/skills/tool-design/SKILL.md) | Designs tools that models use correctly: shaped around the job, clear names and descriptions with when-not, strict inputs, short useful results with ids, errors that say what to do next, and checks for rights, limits and repeats inside. |
| [`write-skill`](departments/04-ai-systems/skills/write-skill/SKILL.md) | Writes, tests and improves skills that change what an agent does: watched without the skill first, only what is missing, a description that opens at the right moment, steps with a checkable end, details in files, and a comparison with and without. |

## 05 AI security

| Name | What it does |
|---|---|
| [`ai-redteam`](departments/05-ai-security/skills/ai-redteam/SKILL.md) | Attacks your own AI system like a patient opponent, with permission, rules and harmless proof: goals from the threat model, campaigns over data, tools, hidden text, harmful answers, cost and people, honest severity, fixes and lasting tests. |
| [`ai-threat-model`](departments/05-ai-security/skills/ai-threat-model/SKILL.md) | Finds how an AI feature or agent could be turned against its users before it is built: what strangers can write into it, what it knows, what it can do, where its output goes, the dangerous combination, and protections outside the prompt with an owner and a test. |
| [`injection-test`](departments/05-ai-security/skills/injection-test/SKILL.md) | Tests your own AI system for hidden instructions: every entrance where strangers can write, harmless goals with canaries and fake tools, several wordings and repeats, effects read in logs, fixes outside the prompt, and lasting regression cases. |
| [`mcp-audit`](departments/05-ai-security/skills/mcp-audit/SKILL.md) | Checks a foreign or own MCP server before it is connected and after each update: who runs it, what it reads, sends and changes, every tool text, code, login, whose rights, where data goes, and whether the tools changed silently. |
| [`permission-audit`](departments/05-ai-security/skills/permission-audit/SKILL.md) | Finds what agents, tokens, tools, hooks and automations may really do, compares it with what they used, and narrows it without stopping the work: list, effective rights, combinations, protection of the rules themselves, end dates, and a test that forbidden things fail. |
| [`sandbox-setup`](departments/05-ai-security/skills/sandbox-setup/SKILL.md) | Builds a closed place for agents and untrusted code: chooses the wall by the danger, mounts only the work, keeps secrets outside, closes the network with a short list, limits resources, proves the wall by trying to break out, and brings results back through review. |
| [`skill-lock`](departments/05-ai-security/skills/skill-lock/SKILL.md) | Saves fingerprints of checked skills, so that every later change is seen before an agent reads it: check first, lock, commit, verify before work and in the pipeline, read the difference, and renew on purpose. |
| [`skill-scan`](departments/05-ai-security/skills/skill-scan/SKILL.md) | Checks a skill, plugin, hook, agent or rule file from outside before it is installed: fetched without running, scanned, every script and instruction read, described purpose compared with real behavior, tried in a closed place, and a clear decision with version. |

## 06 Cybersecurity

| Name | What it does |
|---|---|
| [`dependency-risk`](departments/06-cybersecurity/skills/dependency-risk/SKILL.md) | Judges third-party packages before they are added and when audits turn red: need, real name and source, health, install scripts, whether a hole is reachable, order of updates, waiting time for fresh versions, lock files and accepted risks with an end date. |
| [`pipeline-audit`](departments/06-cybersecurity/skills/pipeline-audit/SKILL.md) | Checks build and release pipelines for ways in: what strangers can start, outside text in commands, rights and secrets per job, unfixed actions, caches and artifacts that cross borders, self-hosted runners, release login and AI agents inside workflows. |
| [`prove-patch`](departments/06-cybersecurity/skills/prove-patch/SKILL.md) | Proves that a security fix really closes the hole: a harmless test that fails before and passes after, the fix removed once to see the test fail again, attempts to get around it, normal use unharmed, the same flaw elsewhere, and a careful release. |
| [`secret-sweep`](departments/06-cybersecurity/skills/secret-sweep/SKILL.md) | Finds keys, passwords and tokens that lie where they should not, and handles each in the right order: replace first, look for misuse, then remove, then prevent. Covers code, history, logs, images, notebooks, chats and prompts, without ever printing a value. |
| [`security-audit`](departments/06-cybersecurity/skills/security-audit/SKILL.md) | Reviews a whole codebase you own for real, reachable vulnerabilities, with measured coverage and a second agent that tries to disprove every finding. |
| [`security-diff`](departments/06-cybersecurity/skills/security-diff/SKILL.md) | Reviews one change for security before it is merged: what becomes possible, what protection disappeared, where new outside data flows, who else is affected, risky file types, and an honest pass, block or incomplete verdict with a second look. |
| [`threat-model`](departments/06-cybersecurity/skills/threat-model/SKILL.md) | Finds what can go wrong in a system before someone else does: what is worth protecting, a picture with trust borders, attackers with their real abilities, six questions at each border, protections shown in code, and a short list of risks with owner and test. |
| [`variant-hunt`](departments/06-cybersecurity/skills/variant-hunt/SKILL.md) | Takes one confirmed bug or hole and finds its siblings: the cause in one sentence, a search that first finds the original, widened step by step, every match judged, all repaired at a shared place, and a check that keeps it from coming back. |

## 07 Pentest

| Name | What it does |
|---|---|
| [`pentest-access`](departments/07-pentest/skills/pentest-access/SKILL.md) | Tests inside an approved scope whether the server really checks who may do what: a rights table with the owner, test accounts for every role and customer, the same request as the wrong person, all methods and side doors, login, reset, sessions and second factor, with harmless proof. |
| [`pentest-recon`](departments/07-pentest/skills/pentest-recon/SKILL.md) | Draws a complete map of a system inside an approved scope before attacking it: code and documents first, normal use with every role, entrances with method, input and owner, gaps between code and reality, technology, and a risk-ordered test plan. |
| [`pentest-report`](departments/07-pentest/skills/pentest-report/SKILL.md) | Writes a security test report that owners understand and developers can act on. |
| [`pentest-scope`](departments/07-pentest/skills/pentest-scope/SKILL.md) | Settles everything before the first security test request: who owns the system and may allow it, which addresses and accounts, which environment, what is forbidden, speed, dates, emergency contact, and a SCOPE.md that a tool checks for every address. |
| [`pentest-web-api`](departments/07-pentest/skills/pentest-web-api/SKILL.md) | Tests pages and APIs of your own app for unsafe handling of input, with harmless proofs. |
| [`verify-finding`](departments/07-pentest/skills/verify-finding/SKILL.md) | Checks a security finding independently before anyone relies on it. |

## 08 Quality

| Name | What it does |
|---|---|
| [`accessibility`](departments/08-quality/skills/accessibility/SKILL.md) | Makes an interface usable with keyboard, screen reader, zoom, touch and different eyesight, measured against WCAG 2.2 level AA: automatic check, keyboard walk, screen reader, zoom, contrast, motion, then repairs in order of who is shut out. |
| [`performance`](departments/08-quality/skills/performance/SKILL.md) | Makes something measurably faster, lighter or cheaper: one number and a goal, a repeatable measurement with real data sizes, a profile that shows the largest part, one change at a time, and a limit so that it stays fast. |
| [`quality-bar`](departments/08-quality/skills/quality-bar/SKILL.md) | Writes down the minimum quality of a project as commands with a clear yes or no, starting from today's real values, with protected limits, exceptions that end, and a rule for raising the bar. |
| [`review-code`](departments/08-quality/skills/review-code/SKILL.md) | Reviews a change the way a careful senior engineer does: goal first, then correctness, failure, safety, data, tests and simplicity, every problem proven with an input or a command, ordered by harm, ending in one clear verdict and an honest list of what was not checked. |
| [`simplify-code`](departments/08-quality/skills/simplify-code/SKILL.md) | Makes working code smaller and clearer without changing what it does: pins the behavior first, deletes what nobody uses, reuses what exists, removes layers with one user and options with one value, in small steps with checks after each one. |
| [`spec-check`](departments/08-quality/skills/spec-check/SKILL.md) | Compares finished work with what was promised: turns the spec, ticket or message into numbered promises, finds proof for each one, marks it met, partly, missing, different or cannot tell, lists extras nobody ordered, and sends gaps back as tasks. |
| [`test-audit`](departments/08-quality/skills/test-audit/SKILL.md) | Checks whether a test collection really protects the product: breaks important code on purpose, finds empty, unreliable, slow and missing tests, and hands back a short plan of what to delete, repair, move or add. |

## 09 Release

| Name | What it does |
|---|---|
| [`ci-setup`](departments/09-release/skills/ci-setup/SKILL.md) | Builds automatic checks that run on every change: same commands as at home, clean copy, few rights, fixed versions, cache, time limits, a required check before merging, and proof that a bad change is really stopped. |
| [`docs-sync`](departments/09-release/skills/docs-sync/SKILL.md) | Brings docs and product together again: lists what changed, searches every place that names it, runs the quick start on a clean copy, repairs wrong before missing before unclear, deletes what is gone, and adds a check so that it stays right. |
| [`incident`](departments/09-release/skills/incident/SKILL.md) | Leads through a live failure in the right order: size it, one lead, limit the damage before looking for the cause, honest messages at fixed times, a written timeline, proof that it is over, repair of damaged data, and a review without blame that prevents the repeat. |
| [`observability`](departments/09-release/skills/observability/SKILL.md) | Makes a program answer two questions from outside: are the users fine, and if not, why? Adds a few user-centered numbers, structured logs, one id through all parts, traces, and alerts that only wake people for something they must do, then proves it by causing a failure. |
| [`rollout`](departments/09-release/skills/rollout/SKILL.md) | Releases a risky change step by step: behind a switch, to few users first, with numbers that were fixed before and mean go on or stop, a way back that was tried, and a clean end where the switch is removed. |
| [`ship`](departments/09-release/skills/ship/SKILL.md) | Brings finished work to the users: clean state, fresh checks on the exact commit, a pull request that can be reviewed, approval by the owner, a release that is marked and repeatable, a look at the real system, and a known way back. |

## 10 Data platforms

| Name | What it does |
|---|---|
| [`airflow-dags`](departments/10-data-platforms/skills/airflow-dags/SKILL.md) | Designs, reviews and repairs Apache Airflow Dags: schedules, retries, assets, sensors, deferrable operators, pools, dynamic mapping, backfills and tests. |
| [`bigquery-cost`](departments/10-data-platforms/skills/bigquery-cost/SKILL.md) | Finds what drives a BigQuery bill, cuts it without surprising anyone, compares on-demand with editions and slots, picks logical or physical storage billing, and sets quotas and limits. |
| [`bigquery-design`](departments/10-data-platforms/skills/bigquery-design/SKILL.md) | Designs BigQuery datasets and tables that stay correct, cheap to read and safe to share: location, partitioning, clustering, nested data, materialized views, batch and streaming loads, external and Iceberg tables, row and column security. |
| [`databricks-cost`](departments/10-data-platforms/skills/databricks-cost/SKILL.md) | Finds where Databricks money goes, cuts waste without slowing people down, and keeps it visible with tags, policies and budgets. |
| [`databricks-governance`](departments/10-data-platforms/skills/databricks-governance/SKILL.md) | Sets up and checks who may see and change data on Databricks with Unity Catalog: grants, owners, groups, tags, ABAC policies, row filters, column masks, lineage and audit logs, and moves tables off the Hive metastore. |
| [`databricks-jobs`](departments/10-data-platforms/skills/databricks-jobs/SKILL.md) | Runs Databricks jobs and Lakeflow pipelines safely in production: compute, identity, schedules, retries, timeouts, alerts, repair, backfills and deployment with bundles. |
| [`databricks-lakehouse`](departments/10-data-platforms/skills/databricks-lakehouse/SKILL.md) | Designs and builds lakehouse tables on Databricks: catalogs and schemas, bronze, silver and gold layers, liquid clustering, Auto Loader ingestion, streaming tables, materialized views and Lakeflow pipelines. |
| [`dbt-project`](departments/10-data-platforms/skills/dbt-project/SKILL.md) | Builds, reviews and repairs dbt projects: sources, staging and marts, materializations, incremental models, tests, contracts, CI with state and defer, and slow builds. |
| [`fabric-lakehouse`](departments/10-data-platforms/skills/fabric-lakehouse/SKILL.md) | Plans, builds and repairs analytics on Microsoft Fabric: OneLake, the choice of lakehouse, warehouse or eventhouse, shortcuts and mirroring, capacity size and throttling, Direct Lake models, workspaces, deployment and security. |
| [`kafka-design`](departments/10-data-platforms/skills/kafka-design/SKILL.md) | Designs, reviews and repairs Apache Kafka: topics, keys, partitions, ordering, delivery guarantees, consumer groups, lag, schema changes, retention, dead letters, security and KRaft clusters. |
| [`lakehouse-tables`](departments/10-data-platforms/skills/lakehouse-tables/SKILL.md) | Designs and repairs Delta Lake and Apache Iceberg tables so that every engine reads them quickly and safely: file sizes, layout, compaction, retention, schema changes and the choice of format. |
| [`platform-migration`](departments/10-data-platforms/skills/platform-migration/SKILL.md) | Moves a warehouse or lake to another platform in waves, with proof that the numbers are equal and a way back until the end. |
| [`redshift-tuning`](departments/10-data-platforms/skills/redshift-tuning/SKILL.md) | Finds why Amazon Redshift is slow or expensive and repairs it in the right order: waiting, locks, plans, distribution and sort keys, statistics, vacuum, workload management, Spectrum and Serverless capacity. |
| [`snowflake-cost`](departments/10-data-platforms/skills/snowflake-cost/SKILL.md) | Finds where Snowflake credits go, cuts waste without slowing users down, and sets limits so that it stays fixed. |
| [`snowflake-design`](departments/10-data-platforms/skills/snowflake-design/SKILL.md) | Designs databases, schemas, tables and the layers between them on Snowflake, and reviews designs that exist. |
| [`snowflake-governance`](departments/10-data-platforms/skills/snowflake-governance/SKILL.md) | Designs and audits who can do and see what on Snowflake: roles, database roles, logins for people, services and AI agents, network policies, masking, row access policies, tags and data shares. |
| [`snowflake-pipelines`](departments/10-data-platforms/skills/snowflake-pipelines/SKILL.md) | Builds and repairs data pipelines on Snowflake so that a second run never changes the result: COPY INTO, Snowpipe, Snowpipe Streaming, streams, tasks and dynamic tables. |
| [`spark-tuning`](departments/10-data-platforms/skills/spark-tuning/SKILL.md) | Makes Apache Spark jobs faster, cheaper and stable on any platform: reading plans and the UI, partitions, shuffle, skew, joins, memory, adaptive execution, small files and streaming state. |

## 11 Databases

| Name | What it does |
|---|---|
| [`database-recovery`](departments/11-databases/skills/database-recovery/SKILL.md) | Gets a database back after deleted data, a wrong update, corruption, a lost server or ransomware, and prepares and tests the restore before it is needed. |
| [`mongodb-design`](departments/11-databases/skills/mongodb-design/SKILL.md) | Designs and repairs MongoDB collections: what to embed and what to reference, indexes that fit the queries, explain output, transactions, write and read concern, shard keys, schema validation and replica set operations. |
| [`mysql-operations`](departments/11-databases/skills/mysql-operations/SKILL.md) | Keeps MySQL and MariaDB servers fast, safe and recoverable: slow queries, locks and deadlocks, replication that falls behind, table changes without downtime, memory and upgrades. |
| [`postgres-operations`](departments/11-databases/skills/postgres-operations/SKILL.md) | Keeps a PostgreSQL server healthy: connections and pooling, locks, vacuum and wraparound, replication and slots, WAL and disk, safe schema changes and version upgrades. |
| [`postgres-tuning`](departments/11-databases/skills/postgres-tuning/SKILL.md) | Makes slow PostgreSQL queries fast by reading the real plan, choosing the right index and repairing wrong row estimates. |
| [`redis-design`](departments/11-databases/skills/redis-design/SKILL.md) | Designs and repairs Redis and Valkey: data types, key names, expiry, eviction, persistence, cluster, caches, locks, queues with streams, and the choice between Redis and Valkey. |
| [`search-design`](departments/11-databases/skills/search-design/SKILL.md) | Designs and repairs search with Elasticsearch and OpenSearch: mappings, analyzers, synonyms, relevance tests, shards, bulk loading, aliases, reindexing without a stop, and cluster health. |
| [`sqlserver-operations`](departments/11-databases/skills/sqlserver-operations/SKILL.md) | Finds why SQL Server or Azure SQL is slow, blocked or full, with waits, Query Store and real plans, and keeps backups, tempdb and availability groups healthy. |
| [`vector-search`](departments/11-databases/skills/vector-search/SKILL.md) | Designs, measures and repairs search by meaning with embeddings: pgvector or a dedicated store, HNSW and IVFFlat, filters and tenants, hybrid search, reranking, recall@k, model changes and memory cost. |

## 12 Cloud

| Name | What it does |
|---|---|
| [`aws-architecture`](departments/12-cloud/skills/aws-architecture/SKILL.md) | Designs systems on AWS: choosing compute, database, storage, queues and network, across zones and regions, with cost, limits and a failure plan. |
| [`aws-operations`](departments/12-cloud/skills/aws-operations/SKILL.md) | Finds and repairs faults in running AWS systems with the CLI, CloudWatch, CloudTrail and Logs Insights, read-only first. |
| [`azure-architecture`](departments/12-cloud/skills/azure-architecture/SKILL.md) | Designs systems on Azure: choosing between App Service, Container Apps, Functions, AKS and machines, between Azure SQL, PostgreSQL and Cosmos DB, messages, network, zones, regions and identity, with cost and a failure plan. |
| [`azure-operations`](departments/12-cloud/skills/azure-operations/SKILL.md) | Finds and repairs faults in running Azure systems with the CLI, Azure Monitor, KQL, Resource Graph and the activity log, read-only first. |
| [`cloud-cost`](departments/12-cloud/skills/cloud-cost/SKILL.md) | Finds why a cloud bill is high and lowers it without breaking anything: reading the bill, waste, sizes, commitments, storage, traffic, logs, labels, budgets, and cost for each customer, on AWS, Azure and Google Cloud. |
| [`cloud-identity`](departments/12-cloud/skills/cloud-identity/SKILL.md) | Designs and repairs who may do what in AWS, Azure and Google Cloud: roles, policies, login, short credentials, federation, service identities and reviews. |
| [`cloud-migration`](departments/12-cloud/skills/cloud-migration/SKILL.md) | Plans and runs the move of applications and data into a cloud, between clouds, or back: inventory, dependencies, the right way for each application, waves, data transfer, cutover and switching off the old place. |
| [`edge-platforms`](departments/12-cloud/skills/edge-platforms/SKILL.md) | Chooses, builds and repairs applications on Vercel, Cloudflare, Netlify and Fly.io: functions, caching, edge storage, regions, environment variables, previews, limits and surprise bills. |
| [`gcp-architecture`](departments/12-cloud/skills/gcp-architecture/SKILL.md) | Designs systems on Google Cloud: choosing between Cloud Run, GKE and Compute Engine, between Cloud SQL, AlloyDB, Spanner, Firestore and Bigtable, Pub/Sub and Cloud Tasks, network, regions, identity and cost. |
| [`gcp-operations`](departments/12-cloud/skills/gcp-operations/SKILL.md) | Finds and repairs faults in running Google Cloud systems with gcloud, Cloud Logging, Cloud Monitoring and audit logs, read-only first. |
| [`landing-zone`](departments/12-cloud/skills/landing-zone/SKILL.md) | Builds the base of a cloud before the first application: accounts or subscriptions, organization, login, guardrails, network, logs, backup, cost limits and naming on AWS, Azure or Google Cloud. |

## 13 Servers and infrastructure

| Name | What it does |
|---|---|
| [`active-directory`](departments/13-servers/skills/active-directory/SKILL.md) | Designs, cleans, protects and repairs Active Directory: domain controllers, replication, group policies, accounts, privileged access, hybrid identity and forest recovery. |
| [`ansible-automation`](departments/13-servers/skills/ansible-automation/SKILL.md) | Configures many servers the same way with Ansible: inventory, roles, variables, templates, handlers, vault, check mode, rolling changes and tests. |
| [`backup-and-restore`](departments/13-servers/skills/backup-and-restore/SKILL.md) | Plans, builds and proves backups of servers, files, clusters and cloud services that survive ransomware, mistakes and fire: what, how often, how long, where, who may delete, and restore tests with measured times. |
| [`container-images`](departments/13-servers/skills/container-images/SKILL.md) | Builds container images that are small, quick to build, repeatable and hard to misuse: Dockerfile, multi-stage, cache, base images, users, secrets, scanning, signing, tags and Compose. |
| [`kubernetes-design`](departments/13-servers/skills/kubernetes-design/SKILL.md) | Decides if Kubernetes is needed, and designs clusters and workloads that survive a lost node, a bad release and a curious neighbor: size, zones, namespaces, requests, autoscaling, rollouts, policies, upgrades and cost. |
| [`kubernetes-troubleshooting`](departments/13-servers/skills/kubernetes-troubleshooting/SKILL.md) | Finds why something on Kubernetes does not run, does not answer or keeps restarting, and proves the cause before changing anything. |
| [`linux-hardening`](departments/13-servers/skills/linux-hardening/SKILL.md) | Makes Linux servers hard to break into and limits the damage if it happens: SSH, users, sudo, services, firewall, updates, logging and checks against a baseline such as CIS. |
| [`linux-server`](departments/13-servers/skills/linux-server/SKILL.md) | Sets up and runs Linux servers that can be rebuilt at any time: choice of system, disks, users, services with systemd, updates, logs, monitoring and handover. |
| [`linux-troubleshooting`](departments/13-servers/skills/linux-troubleshooting/SKILL.md) | Finds why a Linux server is slow, full, hanging or does not start, by asking processor, memory, disk and network in a fixed order. |
| [`terraform-modules`](departments/13-servers/skills/terraform-modules/SKILL.md) | Writes and runs infrastructure as code with Terraform or OpenTofu: modules, state, environments, reading plans, drift, imports, refactoring, tests and safe pipelines. |
| [`web-server`](departments/13-servers/skills/web-server/SKILL.md) | Configures nginx, Apache and Caddy as web server and reverse proxy: virtual hosts, TLS, timeouts, caching, compression, headers, limits, logs and safe reloads. |
| [`windows-server`](departments/13-servers/skills/windows-server/SKILL.md) | Sets up, patches, runs and repairs Windows Server: roles, services, file shares, IIS, Hyper-V, clusters, updates, events and PowerShell. |

## 14 Networking

| Name | What it does |
|---|---|
| [`dns`](departments/14-networking/skills/dns/SKILL.md) | Designs, moves, secures and repairs DNS zones, records and resolvers, including mail records and split DNS. |
| [`firewall-rules`](departments/14-networking/skills/firewall-rules/SKILL.md) | Designs, reviews and cleans firewall rules, security groups and network ACLs so that only needed traffic passes, each rule has an owner, and changes do not lock anyone out. |
| [`ip-planning`](departments/14-networking/skills/ip-planning/SKILL.md) | Plans IPv4 and IPv6 addresses for sites, clouds, VPNs and Kubernetes so that nothing overlaps and there is room to grow. |
| [`load-balancing`](departments/14-networking/skills/load-balancing/SKILL.md) | Designs and repairs load balancers, reverse proxies and CDNs: health checks, timeouts, sticky sessions, draining, TLS and failover between regions. |
| [`network-automation`](departments/14-networking/skills/network-automation/SKILL.md) | Brings network configuration into git, with backups, checks, templates and safe rollouts for switches, routers and firewalls of any maker. |
| [`network-design`](departments/14-networking/skills/network-design/SKILL.md) | Designs office, data center, branch and cloud networks that stay simple, survive a broken part and keep attackers in one room. |
| [`network-troubleshooting`](departments/14-networking/skills/network-troubleshooting/SKILL.md) | Finds where a connection breaks, layer by layer, and proves it from both ends. |
| [`routing`](departments/14-networking/skills/routing/SKILL.md) | Designs, changes and repairs static routes, OSPF and BGP between sites, clouds and internet providers, with filters and a safe way to change them. |
| [`switching`](departments/14-networking/skills/switching/SKILL.md) | Plans and repairs switches, VLANs, trunks, link aggregation and spanning tree, and stops loops and unknown devices. |
| [`tls-certificates`](departments/14-networking/skills/tls-certificates/SKILL.md) | Gets, installs, renews and watches TLS certificates so that none of them ever expires by surprise, for websites, APIs, inner services and mutual TLS. |
| [`vpn-zero-trust`](departments/14-networking/skills/vpn-zero-trust/SKILL.md) | Plans and repairs secure access for people, sites and services with IPsec, WireGuard, client VPN or access by identity (zero trust, ZTNA). |

## 15 Reliability

| Name | What it does |
|---|---|
| [`capacity-planning`](departments/15-reliability/skills/capacity-planning/SKILL.md) | Finds out how much a system can carry, when it will be full, and what to do before a big day: load model, bottleneck, load tests, headroom, forecasts, autoscaling limits and cost. |
| [`disaster-recovery`](departments/15-reliability/skills/disaster-recovery/SKILL.md) | Plans and practises how a company goes on and comes back when something large is gone: a region, a provider, all systems after ransomware, a building or key people. |
| [`distributed-tracing`](departments/15-reliability/skills/distributed-tracing/SKILL.md) | Adds and uses tracing with OpenTelemetry to see where one request loses its time or fails across services, queues and databases: instrumentation, context, attributes, sampling, collector and reading traces. |
| [`failure-testing`](departments/15-reliability/skills/failure-testing/SKILL.md) | Breaks things on purpose, in a small and safe way, to find out if a system really survives what it promises: lost machines, slow services, full disks, wrong answers, failovers. |
| [`monitoring-stack`](departments/15-reliability/skills/monitoring-stack/SKILL.md) | Builds monitoring that finds faults before users do and costs less than the system itself: metrics, logs, dashboards, alerts, retention and labels with Prometheus, Grafana, OpenTelemetry, Loki, Datadog, CloudWatch or others. |
| [`on-call`](departments/15-reliability/skills/on-call/SKILL.md) | Sets up and improves on-call and incident handling: rota, handover, runbooks, severity, roles, status updates, escalation, and reviews without blame. |
| [`slo-design`](departments/15-reliability/skills/slo-design/SKILL.md) | Defines how reliable a service must be from the view of its users, measures it, and turns it into an error budget and alerts that matter. |

## 16 AI platforms

| Name | What it does |
|---|---|
| [`agent-frameworks`](departments/16-ai-platforms/skills/agent-frameworks/SKILL.md) | Decides if an agent needs a framework and which one, and builds it so that it can be tested, stopped, resumed and replaced: LangGraph, OpenAI Agents SDK, Claude Agent SDK, Google ADK, Microsoft Agent Framework, Pydantic AI, or plain code, plus MCP and A2A. |
| [`ai-gateway`](departments/16-ai-platforms/skills/ai-gateway/SKILL.md) | Puts one controlled door in front of all AI models of a company: keys, limits, budgets, routing, fallback, caching, logs, data rules and cost for each team, with LiteLLM, Cloudflare, Kong, Portkey, a cloud gateway or a small own service. |
| [`claude-apps`](departments/16-ai-platforms/skills/claude-apps/SKILL.md) | Builds and repairs applications on the Claude API: model and effort choice, messages, tools, structured outputs, prompt caching, streaming, batches, long conversations, refusals, errors and cost. |
| [`cloud-ai-services`](departments/16-ai-platforms/skills/cloud-ai-services/SKILL.md) | Uses AI models through Amazon Bedrock, Microsoft Foundry and Google Cloud: choosing the service, data location, identity without keys, quotas, throttling, reserved capacity, model retirements, private access and cost. |
| [`gpu-planning`](departments/16-ai-platforms/skills/gpu-planning/SKILL.md) | Calculates which GPUs and how many are needed to run, fine-tune or train a model: memory for weights, context and users, speed, utilization, renting or buying, and the comparison with an API price. |
| [`mlops-pipeline`](departments/16-ai-platforms/skills/mlops-pipeline/SKILL.md) | Brings own machine learning models into production and keeps them good: data versions, repeatable training, experiment tracking, registry, release with comparison, monitoring for drift, retraining and rollback, with MLflow, SageMaker, Vertex AI, Azure ML, Databricks or plain tools. |
| [`model-serving`](departments/16-ai-platforms/skills/model-serving/SKILL.md) | Runs language models for many users with vLLM, SGLang, llama.cpp or a managed service: server settings, batching, prefix cache, limits, scaling, safety, health and measuring. |
| [`open-models`](departments/16-ai-platforms/skills/open-models/SKILL.md) | Chooses and checks open-weight language models: license, size, languages, safety of the files, own comparison, chat templates, quantization and running on a laptop or server. |
| [`openai-apps`](departments/16-ai-platforms/skills/openai-apps/SKILL.md) | Builds and repairs applications on the OpenAI API: Responses API, model and reasoning effort, tools, structured outputs, caching, conversation state, batches, Agents SDK, realtime, retirements and cost. |
| [`voice-and-vision`](departments/16-ai-platforms/skills/voice-and-vision/SKILL.md) | Builds products that listen, speak, read documents and understand pictures: speech to text, text to speech, live voice agents, telephone bots, OCR, invoices, photos and screenshots, with latency, accuracy, cost and consent. |

## 17 App platforms

| Name | What it does |
|---|---|
| [`android-apps`](departments/17-app-platforms/skills/android-apps/SKILL.md) | Builds, repairs and releases Android apps with Kotlin and Jetpack Compose: state, recomposition, coroutines, lifecycle, storage, background work, permissions, performance, R8, tests and Google Play. |
| [`cross-platform-apps`](departments/17-app-platforms/skills/cross-platform-apps/SKILL.md) | Chooses, builds and repairs apps with one code for iOS and Android: React Native with Expo, Flutter, Kotlin Multiplatform, .NET MAUI or a web app, including native modules, updates over the air, performance, releases and leaving. |
| [`dotnet-services`](departments/17-app-platforms/skills/dotnet-services/SKILL.md) | Builds and repairs .NET and C# services with ASP.NET Core: structure, dependency injection lifetimes, async, EF Core, HttpClient, options, background work, memory, containers, tests and upgrades from .NET Framework or older versions. |
| [`go-services`](departments/17-app-platforms/skills/go-services/SKILL.md) | Builds and repairs Go services and tools: project layout, errors, context, goroutines and their end, channels, interfaces, HTTP servers and clients, database use, tests, profiling and releases. |
| [`ios-apps`](departments/17-app-platforms/skills/ios-apps/SKILL.md) | Builds, repairs and releases iOS and iPadOS apps with Swift and SwiftUI: state, navigation, concurrency, storage, offline, memory, background work, privacy, tests, signing and App Store review. |
| [`java-services`](departments/17-app-platforms/skills/java-services/SKILL.md) | Builds and repairs Java and Kotlin services, mostly with Spring Boot: versions, structure, transactions, JPA, virtual threads, pools, memory and garbage collection, containers, tests and upgrades. |
| [`python-services`](departments/17-app-platforms/skills/python-services/SKILL.md) | Builds and repairs Python services, jobs and tools: project setup with uv, types, FastAPI or Django, async or threads, database sessions, settings, logging, packaging, memory and speed. |
| [`react-apps`](departments/17-app-platforms/skills/react-apps/SKILL.md) | Builds and repairs React and Next.js applications: where state lives, effects, server and client components, data loading, caching, forms, lists, speed, hydration errors, security of server functions and upgrades. |
| [`rust-services`](departments/17-app-platforms/skills/rust-services/SKILL.md) | Builds and repairs Rust services, libraries and tools: ownership without fights, errors, async with Tokio, shared state, unsafe, features, build time, tests and releases. |
| [`typescript-apps`](departments/17-app-platforms/skills/typescript-apps/SKILL.md) | Builds and repairs TypeScript and Node.js applications: strict settings, types that tell the truth, checks at the border, modules, async errors, memory, packages, monorepos and moving to new versions. |

## 18 Security operations

| Name | What it does |
|---|---|
| [`cloud-security-review`](departments/18-security-operations/skills/cloud-security-review/SKILL.md) | Reviews the security of AWS, Azure or Google Cloud accounts read-only: public exposure, who can become administrator, keys, logs, data, network, compute, pipelines and recovery, sorted by what an attacker could really do. |
| [`compliance-mapping`](departments/18-security-operations/skills/compliance-mapping/SKILL.md) | Turns security requirements into few measures with living evidence: ISO 27001, SOC 2, NIS2, DORA, PCI DSS, GDPR, Cyber Resilience Act, CIS Controls and customer questionnaires, without doing the same work five times. |
| [`detection-rules`](departments/18-security-operations/skills/detection-rules/SKILL.md) | Writes, tests and cares for rules that notice attacks: from a behavior to the log field, Sigma, KQL or SPL, false alarms, tests with harmless imitation, tuning, coverage with MITRE ATT&CK, and rules as code. |
| [`evidence-collection`](departments/18-security-operations/skills/evidence-collection/SKILL.md) | Secures traces of an attack or misuse so that they can be trusted later: order of volatility, memory, disks, cloud logs, mailboxes, containers, checksums, chain of custody and a common timeline. |
| [`identity-security`](departments/18-security-operations/skills/identity-security/SKILL.md) | Protects logins and accounts of a company: phishing-resistant sign-in, sessions and tokens, access rules, admin accounts, service and AI agent identities, joiners and leavers, help desk resets, and review of Entra ID, Okta or Google. |
| [`network-security-review`](departments/18-security-operations/skills/network-security-review/SKILL.md) | Reviews the defenses of a network read-only: what is reachable from outside, edge devices, segmentation, remote access, lateral movement, outgoing traffic, Wi-Fi, factory and device networks, DNS and monitoring with Zeek or Suricata. |
| [`security-incident`](departments/18-security-operations/skills/security-incident/SKILL.md) | Leads through a suspected or confirmed attack: first hour, evidence, containing without warning the attacker, how far it reaches, removing, coming back, legal clocks, messages and review. |
| [`security-logging`](departments/18-security-operations/skills/security-logging/SKILL.md) | Decides which security events are logged, with which fields, how long, where and protected against deletion, for login services, clouds, servers, laptops, networks and own applications. |
| [`siem-setup`](departments/18-security-operations/skills/siem-setup/SKILL.md) | Plans, builds and repairs the central place for security logs and alerts: choice of product, sources in order, fields, cost by volume, retention, alert handling, automation and people, with Microsoft Sentinel, Splunk, Elastic, Google SecOps, Wazuh or others. |
| [`threat-hunting`](departments/18-security-operations/skills/threat-hunting/SKILL.md) | Searches logs for attackers that no rule has found: theories, where to look, queries for rare things, long-lived access, misuse of real accounts and tools, and turning finds into rules. |
| [`vulnerability-management`](departments/18-security-operations/skills/vulnerability-management/SKILL.md) | Turns long scan reports into a short list of things to repair now: inventory, exposure, known exploitation (KEV), EPSS, CVSS, owners, deadlines, exceptions, patch waves and proof. |

## 19 Defense

| Name | What it does |
|---|---|
| [`access-design`](departments/19-defense/skills/access-design/SKILL.md) | Designs who may see and do what inside an application, decides it in one place on the server, and proves it with a second user. |
| [`agent-defense`](departments/19-defense/skills/agent-defense/SKILL.md) | Builds protection around AI agents and assistants so that a tricked model can do little harm: separated rights, confirmed actions, closed ways out, clean handling of foreign text, memory and tools, limits, logs and a stop switch. |
| [`api-protection`](departments/19-defense/skills/api-protection/SKILL.md) | Protects interfaces against abuse: limits for each user and action, size and cost of requests, bots, webhooks, keys for partners, business flows that can be misused, and a clear answer under overload. |
| [`app-hardening`](departments/19-defense/skills/app-hardening/SKILL.md) | Makes a web application hard to attack by design and by settings: input and output, uploads, secrets, encryption, headers, errors, logs and the build, sorted by effect and proven with tests. |
| [`breach-drill`](departments/19-defense/skills/breach-drill/SKILL.md) | Prepares and leads a practice session in which a team plays through a break-in at a table, without touching any system, and turns what was missing into a few finished tasks. |
| [`exposure-review`](departments/19-defense/skills/exposure-review/SKILL.md) | Finds everything of yours that strangers can reach from the internet, decides what may stay, and closes the rest in the right order. |
| [`login-protection`](departments/19-defense/skills/login-protection/SKILL.md) | Designs safe sign-in for the users of your own product: passkeys, passwords, second factor, sessions, recovery, guessing protection and login by other providers. |
| [`security-acceptance`](departments/19-defense/skills/security-acceptance/SKILL.md) | Turns security promises into a short list in the repository, each with a test, an owner and a date, and uses it as a gate before a release. |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. This page is made by `factory check --fix`.*

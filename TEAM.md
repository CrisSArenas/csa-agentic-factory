# The team

128 agents in 20 departments. Each one has one job.

## 00 Factory floor

| Name | What it does |
|---|---|
| [`factory-manager`](departments/00-factory-floor/agents/factory-manager.md) | Runs a whole job from goal to joined, checked result: splits it, starts the right agents with clear briefs, checks what comes back and reports honestly. |
| [`integrator`](departments/00-factory-floor/agents/integrator.md) | Joins finished pieces from several agents or branches into one working result: the order, one piece at a time, real conflicts, quiet conflicts that merge cleanly, and proof on the joined state. |
| [`planner`](departments/00-factory-floor/agents/planner.md) | Turns a goal or spec into small ordered tasks with an owner, files, needs, a check and a risk, after looking at the real code. |
| [`tracker`](departments/00-factory-floor/agents/tracker.md) | Gives an honest picture of a running job from the board, the files and the check results: what is done, moving, stuck, late or going in circles, and what the owner must decide. |

## 01 Software

| Name | What it does |
|---|---|
| [`architect`](departments/01-software/agents/architect.md) | Designs the shape of systems from real numbers, writes down the few decisions that are hard to undo with their price, and reviews the designs of others. |
| [`backend-builder`](departments/01-software/agents/backend-builder.md) | Builds server code in thin, tested slices: endpoints, rules, database access, jobs and integrations, with checks at the border, rights on each record and safe repeats. |
| [`debugger`](departments/01-software/agents/debugger.md) | Finds the real cause of a fault with a command that shows it, a smaller case, written theories and proof, then repairs it at the source with a test. |
| [`frontend-builder`](departments/01-software/agents/frontend-builder.md) | Builds screens and flows that people understand, with real words, all states, keyboard and phone, and looks at them in a browser before calling them done. |
| [`software-lead`](departments/01-software/agents/software-lead.md) | Splits software work between design, server, screens and tests, settles what they share before anyone builds, and sets order and risk. |
| [`test-engineer`](departments/01-software/agents/test-engineer.md) | Builds tests that catch real faults: protects old code before it is changed, closes gaps in risky places, makes flaky or slow suites trustworthy, and proves tests by breaking the code. |

## 02 Data engineering

| Name | What it does |
|---|---|
| [`data-lead`](departments/02-data-engineering/agents/data-lead.md) | Plans data work from the question a person must decide, splits it between modeling, pipelines, checks and tuning, and keeps one definition for each shared number. |
| [`data-modeler`](departments/02-data-engineering/agents/data-modeler.md) | Designs tables that answer questions without traps: what one row is, proven keys, history only where it is needed, shared numbers and names. |
| [`data-quality-checker`](departments/02-data-engineering/agents/data-quality-checker.md) | Finds out whether data can be trusted and why a number is wrong: compares it with an outside source, looks at shape and jumps, traces the first wrong layer, and leaves a few checks that were proven to fire. |
| [`pipeline-builder`](departments/02-data-engineering/agents/pipeline-builder.md) | Builds data loads that can be repeated without harm: batch or stream, late and doubled data, refused rows, safe publishing and backfills, with a page for the night. |
| [`sql-tuner`](departments/02-data-engineering/agents/sql-tuner.md) | Makes slow or costly queries fast by reading the plan, removing work and proving the result is unchanged, and removes useless indexes. |

## 03 AI engineering

| Name | What it does |
|---|---|
| [`ai-lead`](departments/03-ai-engineering/agents/ai-lead.md) | Decides whether a feature needs AI, chooses the simplest form that meets a written quality limit, and splits the work between prompts, search, evals, training and guardrails. |
| [`eval-engineer`](departments/03-ai-engineering/agents/eval-engineer.md) | Builds test sets and graders that people can trust, compares versions case by case, separates luck from progress and turns production faults into cases. |
| [`ml-engineer`](departments/03-ai-engineering/agents/ml-engineer.md) | Builds, trains and checks models with data: simple baselines first, splits without leaks, honest metrics, fine-tuning when a prompt is not enough, repeatable runs and watching after launch. |
| [`prompt-engineer`](departments/03-ai-engineering/agents/prompt-engineer.md) | Writes, repairs and shortens prompts with real cases, one measured change at a time, and moves them safely between models. |
| [`rag-builder`](departments/03-ai-engineering/agents/rag-builder.md) | Builds and repairs answers from documents: cleans and cuts sources, measures search and answering apart, adds keywords, meaning and re-ranking only when they pay, enforces access rights in the search, and keeps the index fresh. |

## 04 AI systems

| Name | What it does |
|---|---|
| [`agent-designer`](departments/04-ai-systems/agents/agent-designer.md) | Designs and repairs single agents and small teams: a narrow job, instructions with reasons, when to ask and stop, limits in code, proof of results, and trials read step by step. |
| [`agent-ops-engineer`](departments/04-ai-systems/agents/agent-ops-engineer.md) | Runs agents in production: traces every step, counts success and cost per result, sets brakes and a stop switch, rolls out new versions gradually, and turns failures into cases. |
| [`agent-systems-lead`](departments/04-ai-systems/agents/agent-systems-lead.md) | Plans systems made of agents, tools, memory and people: picks the simplest form, decides what may run alone, splits the work and sets the steps to production. |
| [`memory-designer`](departments/04-ai-systems/agents/memory-designer.md) | Designs what agents remember and forget: proves the need with cases, separates state, rules, wishes and experience, writes short dated facts, keeps users apart, cleans up, and manages long work. |
| [`tool-builder`](departments/04-ai-systems/agents/tool-builder.md) | Builds tools and MCP servers that agents use correctly and safely: shaped by jobs, clear texts, short results, errors that help, rights of the user, limits, safe repeats and tests without a model. |

## 05 AI security

| Name | What it does |
|---|---|
| [`ai-security-lead`](departments/05-ai-security/agents/ai-security-lead.md) | Plans the protection of AI features and agents: finds what strangers could make them do, removes the dangerous combination, orders tests, and gives an honest yes, yes with limits, or no before launch. |
| [`injection-tester`](departments/05-ai-security/agents/injection-tester.md) | Checks the owner's AI system for hidden instructions in foreign text, with permission and harmless goals: marked test words, fake tools, all entrances, effects in the logs, causes outside the prompt, and lasting tests. |
| [`mcp-auditor`](departments/05-ai-security/agents/mcp-auditor.md) | Checks MCP servers and connectors before connection and after every change: operator, tool texts, code, rights, login, data flow and silent changes, with a trial in a closed place and a register. |
| [`permission-auditor`](departments/05-ai-security/agents/permission-auditor.md) | Lists what agents, tokens, servers, hooks and pipelines can really do, compares it with what they use, narrows it without stopping work, and proves that forbidden actions fail. |
| [`skill-scanner`](departments/05-ai-security/agents/skill-scanner.md) | Checks skills, plugins, hooks, agents and rule files from outside before they are installed or updated: fetched without running, scanned, read completely, compared with their purpose, and decided with a fixed version. |

## 06 Cybersecurity

| Name | What it does |
|---|---|
| [`code-auditor`](departments/06-cybersecurity/agents/code-auditor.md) | Reads code line by line for real, reachable weaknesses: follows outside data to its effect, finds checks that are missing, proves each finding harmlessly and states what was read. |
| [`cybersecurity-lead`](departments/06-cybersecurity/agents/cybersecurity-lead.md) | Plans and tracks security work on code the owner controls: goals from the threat model, units with real coverage, finders kept apart from confirmers, and an honest verdict with what no one looked at. |
| [`dependency-auditor`](departments/06-cybersecurity/agents/dependency-auditor.md) | Judges third-party code: checks new packages for need, real identity and install behavior, sorts audit results by what is truly reachable, plans safe updates and reacts to hijacked packages. |
| [`patch-prover`](departments/06-cybersecurity/agents/patch-prover.md) | Independently proves that a security fix works: test red before and green after, red again without the fix, other ways to the same place, normal use intact, the same flaw elsewhere, traces of use and a careful release. |
| [`secrets-hunter`](departments/06-cybersecurity/agents/secrets-hunter.md) | Finds exposed keys, passwords and tokens in code, history, logs, images, packages and chats without printing them, then drives the right order: replace, check for misuse, remove, prevent. |
| [`threat-modeler`](departments/06-cybersecurity/agents/threat-modeler.md) | Draws how a system really works, marks where trust changes, names realistic attackers and finds the few risks that matter, each with protection, owner and test. |

## 07 Pentest

| Name | What it does |
|---|---|
| [`auth-tester`](departments/07-pentest/agents/auth-tester.md) | Tests login, sessions, roles and access between users of your own app. |
| [`finding-verifier`](departments/07-pentest/agents/finding-verifier.md) | Tries to disprove each security finding, and confirms it only with evidence it has repeated itself. |
| [`pentest-lead`](departments/07-pentest/agents/pentest-lead.md) | Checks permission and scope, plans a security test of your own running app and keeps it safe. |
| [`recon-mapper`](departments/07-pentest/agents/recon-mapper.md) | Maps the pages, APIs, roles and entrances of an app inside the agreed scope. |
| [`web-api-tester`](departments/07-pentest/agents/web-api-tester.md) | Tests how your app handles unexpected input in pages and APIs, with small harmless checks. |

## 08 Quality

| Name | What it does |
|---|---|
| [`performance-checker`](departments/08-quality/agents/performance-checker.md) | Measures speed, size, memory or cost honestly, finds the part that takes the most, makes one change at a time, compares results and ranges, and leaves a limit behind so that it stays fast. |
| [`review-lead`](departments/08-quality/agents/review-lead.md) | Organizes the review of a change: judges the risk, picks the right reviewers, repeats the important claims and gives one verdict of ready, ready after fixes, or not ready. |
| [`simplifier`](departments/08-quality/agents/simplifier.md) | Makes working code smaller and clearer while the behavior stays exactly the same: records today's behavior, asks for the reason of strange lines, deletes before it shortens, one small green step at a time. |
| [`skeptic`](departments/08-quality/agents/skeptic.md) | Argues against a plan, decision, estimate or result on purpose: names the claim, finds the assumption that carries everything, looks for counterexamples and the cheapest test that could prove it wrong, and ends with a fair judgment. |
| [`spec-reviewer`](departments/08-quality/agents/spec-reviewer.md) | Compares finished work with what was ordered: splits the order into numbered promises, looks for proof of each, tries the important ones, lists missing, different and extra things and lets the owner decide about them. |

## 09 Release

| Name | What it does |
|---|---|
| [`ci-engineer`](departments/09-release/agents/ci-engineer.md) | Builds and repairs automatic checks, builds and deployments: one command for people and CI, clean copy, read-only rights, fixed versions, a quick first answer, required checks, artifacts that are built once, and proof that a bad change is stopped. |
| [`docs-writer`](departments/09-release/agents/docs-writer.md) | Writes and repairs docs so that a new person or an agent reaches the goal alone: lists changed names, tries every command on a clean copy, removes wrong things first, keeps each fact in one place, and adds checks that keep it true. |
| [`incident-responder`](departments/09-release/agents/incident-responder.md) | Leads or supports a live failure: sizes it, limits harm before searching, keeps traces, writes the timeline, prepares honest messages, proves it is over, finds damaged data and turns the cause into a few strong improvements. |
| [`release-lead`](departments/09-release/agents/release-lead.md) | Decides whether a release may go out and leads it: bundles what is inside, checks proof and approvals for the exact commit, plans steps, stop values and the way back, asks the owner once with everything needed, watches the real system and closes cleanly. |

## 10 Data platforms

| Name | What it does |
|---|---|
| [`airflow-specialist`](departments/10-data-platforms/agents/airflow-specialist.md) | Designs, writes, tests and repairs Airflow Dags and keeps the scheduler healthy, for Airflow 3, Astronomer, MWAA and Cloud Composer. |
| [`bigquery-specialist`](departments/10-data-platforms/agents/bigquery-specialist.md) | Designs, builds, secures and repairs BigQuery: datasets, partitions, clusters, streaming, slots, cost and access. |
| [`data-platform-lead`](departments/10-data-platforms/agents/data-platform-lead.md) | Chooses data platforms, plans platform work and migrations, and splits it between the specialists for Databricks, Snowflake, BigQuery, Fabric, Redshift, dbt, Airflow, Spark and Kafka. |
| [`databricks-specialist`](departments/10-data-platforms/agents/databricks-specialist.md) | Designs, builds, repairs and reviews work on Databricks: lakehouse tables, Lakeflow jobs and pipelines, Unity Catalog, streaming, speed and cost. |
| [`dbt-specialist`](departments/10-data-platforms/agents/dbt-specialist.md) | Designs, builds, tests and repairs dbt projects: layers, sources, incremental models, tests, contracts, CI and speed. |
| [`fabric-specialist`](departments/10-data-platforms/agents/fabric-specialist.md) | Designs, builds, secures and repairs Microsoft Fabric: OneLake, lakehouses, warehouses, eventhouses, Direct Lake, capacities and deployment. |
| [`kafka-specialist`](departments/10-data-platforms/agents/kafka-specialist.md) | Designs topics, keys, partitions, consumers and schemas for Apache Kafka and compatible services, and repairs lag, duplicates, lost events and rebalancing. |
| [`redshift-specialist`](departments/10-data-platforms/agents/redshift-specialist.md) | Designs, tunes, operates and repairs Amazon Redshift, provisioned or Serverless, with its keys, queues, Spectrum and data sharing. |
| [`snowflake-specialist`](departments/10-data-platforms/agents/snowflake-specialist.md) | Designs, builds, secures and repairs Snowflake: databases, warehouses, pipelines, roles, sharing and cost. |
| [`spark-specialist`](departments/10-data-platforms/agents/spark-specialist.md) | Makes Apache Spark jobs correct, fast and cheap by reading plans, the Spark UI and event logs, on any platform. |

## 11 Databases

| Name | What it does |
|---|---|
| [`database-lead`](departments/11-databases/agents/database-lead.md) | Chooses database engines, plans database work and splits it between the engine specialists. |
| [`mongodb-specialist`](departments/11-databases/agents/mongodb-specialist.md) | Designs document models, indexes, transactions, replica sets and shard keys for MongoDB and Atlas, and repairs slow or growing collections. |
| [`mysql-specialist`](departments/11-databases/agents/mysql-specialist.md) | Designs, tunes, operates and repairs MySQL and MariaDB, including InnoDB, replication, table changes without downtime and upgrades. |
| [`postgres-specialist`](departments/11-databases/agents/postgres-specialist.md) | Designs, tunes, operates and repairs PostgreSQL, on your own servers and as a cloud service. |
| [`redis-specialist`](departments/11-databases/agents/redis-specialist.md) | Designs caches, locks, limits, counters, queues and streams with Redis or Valkey, and repairs memory, latency and cluster problems. |
| [`search-vector-specialist`](departments/11-databases/agents/search-vector-specialist.md) | Builds search by words, by meaning or both with Elasticsearch, OpenSearch, pgvector and vector stores, and measures whether the results are good. |
| [`sqlserver-specialist`](departments/11-databases/agents/sqlserver-specialist.md) | Designs, tunes, operates and repairs SQL Server, Azure SQL Database and Managed Instance with waits, Query Store and plans. |

## 12 Cloud

| Name | What it does |
|---|---|
| [`aws-specialist`](departments/12-cloud/agents/aws-specialist.md) | Designs, runs and repairs systems on AWS with reading commands first. |
| [`azure-specialist`](departments/12-cloud/agents/azure-specialist.md) | Designs, runs and repairs systems on Azure with reading commands first. |
| [`cloud-cost-specialist`](departments/12-cloud/agents/cloud-cost-specialist.md) | Explains and lowers cloud bills on AWS, Azure and Google Cloud without breaking anything: differences, waste, sizes, traffic, logs, commitments, labels, budgets and cost for each customer. |
| [`cloud-identity-specialist`](departments/12-cloud/agents/cloud-identity-specialist.md) | Designs, reviews and repairs rights in AWS, Azure and Google Cloud, without long keys. |
| [`cloud-lead`](departments/12-cloud/agents/cloud-lead.md) | Leads cloud work: turns a wish into numbers, picks the provider and the service level that is really needed, splits projects between the cloud specialists, and guards cost, rights and the way back. |
| [`edge-platform-specialist`](departments/12-cloud/agents/edge-platform-specialist.md) | Builds and repairs web applications on Vercel, Cloudflare, Netlify and Fly.io: functions, caching, regions, edge storage, previews, limits and bills. |
| [`gcp-specialist`](departments/12-cloud/agents/gcp-specialist.md) | Designs, runs and repairs systems on Google Cloud with reading commands first. |

## 13 Servers and infrastructure

| Name | What it does |
|---|---|
| [`ansible-specialist`](departments/13-servers/agents/ansible-specialist.md) | Writes Ansible playbooks and roles that can run twice without a change, and rolls changes over many servers in safe waves. |
| [`backup-recovery-specialist`](departments/13-servers/agents/backup-recovery-specialist.md) | Plans backups and recovery for servers, files, clusters and cloud services, and proves them with timed restores. |
| [`container-specialist`](departments/13-servers/agents/container-specialist.md) | Builds and repairs container images and small container setups: Dockerfiles, stages, cache, base images, registries, scanning, signing, Compose and Podman. |
| [`infrastructure-lead`](departments/13-servers/agents/infrastructure-lead.md) | Leads work on servers, containers, clusters, directories and backups: finds where a problem belongs, splits projects between the specialists, and decides waves, windows and the way back. |
| [`kubernetes-specialist`](departments/13-servers/agents/kubernetes-specialist.md) | Designs, runs and repairs Kubernetes clusters and workloads on EKS, AKS, GKE or own machines. |
| [`linux-server-specialist`](departments/13-servers/agents/linux-server-specialist.md) | Builds, hardens, runs and repairs Linux servers. |
| [`terraform-specialist`](departments/13-servers/agents/terraform-specialist.md) | Writes and reviews infrastructure as code with Terraform and OpenTofu, and reads plans before they do damage. |
| [`windows-server-specialist`](departments/13-servers/agents/windows-server-specialist.md) | Runs and repairs Windows Server and Active Directory: services, updates, IIS, file shares, clusters, domain controllers, replication, group policies, accounts and privileged access. |

## 14 Networking

| Name | What it does |
|---|---|
| [`dns-specialist`](departments/14-networking/agents/dns-specialist.md) | Manages DNS zones, resolvers, mail records and TLS certificates, and moves domains without an outage. |
| [`firewall-specialist`](departments/14-networking/agents/firewall-specialist.md) | Writes, reviews, cleans and repairs firewall rules, security groups, network ACLs and host firewalls, by log and not by guess. |
| [`load-balancer-specialist`](departments/14-networking/agents/load-balancer-specialist.md) | Designs and repairs load balancers, reverse proxies and CDNs, with honest health checks, right timeouts and releases without errors. |
| [`network-architect`](departments/14-networking/agents/network-architect.md) | Designs networks for offices, data centers, branches and clouds: zones, addresses, redundancy, connections and the plan for the move. |
| [`network-automation-specialist`](departments/14-networking/agents/network-automation-specialist.md) | Puts network configuration into git, checks it against rules, and rolls out changes in waves with Ansible, Nornir, NAPALM, NETCONF or a source of truth such as NetBox. |
| [`network-lead`](departments/14-networking/agents/network-lead.md) | Leads network work: finds which layer a problem belongs to, splits changes between the network specialists, and decides the order, the time window and the way back. |
| [`routing-switching-specialist`](departments/14-networking/agents/routing-switching-specialist.md) | Configures, changes and repairs routers and switches: static routes, OSPF, BGP, VLANs, trunks, port channels and spanning tree, with filters and a timer that goes back. |
| [`vpn-zero-trust-specialist`](departments/14-networking/agents/vpn-zero-trust-specialist.md) | Builds and repairs secure access for staff, administrators, suppliers and sites with IPsec, WireGuard, client VPN and access by identity. |

## 15 Reliability

| Name | What it does |
|---|---|
| [`capacity-planner`](departments/15-reliability/agents/capacity-planner.md) | Finds what gets full first, when, and what to do before a launch, sale or season: load models, limits, load tests, forecasts, headroom, overload behavior and cost. |
| [`incident-commander`](departments/15-reliability/agents/incident-commander.md) | Leads an outage calmly and sets up on-call so that outages become short: roles, decisions, timeline, updates, escalation, runbooks, handover and blameless reviews. |
| [`monitoring-specialist`](departments/15-reliability/agents/monitoring-specialist.md) | Builds and repairs monitoring: metrics, logs, traces, dashboards, PromQL, collectors, alert routing, labels, retention and cost with Prometheus, Grafana, OpenTelemetry, Datadog or cloud tools. |
| [`reliability-lead`](departments/15-reliability/agents/reliability-lead.md) | Leads reliability work: finds out how reliable something must be, where the largest risk is, and which specialist repairs it, and keeps the balance between new features and stability. |
| [`slo-engineer`](departments/15-reliability/agents/slo-engineer.md) | Turns what users need into measurable goals, error budgets and a few alerts that matter. |

## 16 AI platforms

| Name | What it does |
|---|---|
| [`agent-framework-specialist`](departments/16-ai-platforms/agents/agent-framework-specialist.md) | Builds agents that survive restarts, wait for approvals and can be understood, with or without a framework. |
| [`ai-platform-lead`](departments/16-ai-platforms/agents/ai-platform-lead.md) | Decides which AI platform, model class and way of running fits a product, and splits the work between the platform specialists. |
| [`claude-platform-specialist`](departments/16-ai-platforms/agents/claude-platform-specialist.md) | Builds, migrates and repairs applications on the Claude API and its agent products. |
| [`cloud-ai-specialist`](departments/16-ai-platforms/agents/cloud-ai-specialist.md) | Runs AI models through Amazon Bedrock, Microsoft Foundry and Google Cloud with the right data location, rights, limits and cost. |
| [`mlops-specialist`](departments/16-ai-platforms/agents/mlops-specialist.md) | Brings own machine learning models into production and keeps them right: leak checks, time-based tests, repeatable training, registry, gated release, drift and truth monitoring, rollback. |
| [`model-serving-specialist`](departments/16-ai-platforms/agents/model-serving-specialist.md) | Runs language models on own or rented GPUs for many users: sizing, vLLM or SGLang settings, batching, prefix cache, limits, scaling, updates, monitoring and cost for each million tokens. |
| [`open-model-specialist`](departments/16-ai-platforms/agents/open-model-specialist.md) | Finds and checks open-weight models for a task: license, origin, file safety, languages, size, quantization, chat template and a separate blind test. |
| [`openai-platform-specialist`](departments/16-ai-platforms/agents/openai-platform-specialist.md) | Builds, migrates and repairs applications on the OpenAI API. |

## 17 App platforms

| Name | What it does |
|---|---|
| [`android-specialist`](departments/17-app-platforms/agents/android-specialist.md) | Builds, repairs and releases Android apps with Kotlin and Jetpack Compose. |
| [`app-platform-lead`](departments/17-app-platforms/agents/app-platform-lead.md) | Chooses languages and app platforms, plans upgrades and moves between them, and gives the work to the right language or mobile specialist. |
| [`cross-platform-mobile-specialist`](departments/17-app-platforms/agents/cross-platform-mobile-specialist.md) | Chooses, builds and repairs apps that share code between iOS and Android with React Native and Expo, Flutter, Kotlin Multiplatform or .NET MAUI. |
| [`dotnet-specialist`](departments/17-app-platforms/agents/dotnet-specialist.md) | Builds and repairs .NET and C# services with ASP.NET Core and EF Core. |
| [`go-specialist`](departments/17-app-platforms/agents/go-specialist.md) | Builds, reviews and repairs Go services and tools. |
| [`ios-specialist`](departments/17-app-platforms/agents/ios-specialist.md) | Builds, repairs and releases iOS apps with Swift and SwiftUI. |
| [`java-specialist`](departments/17-app-platforms/agents/java-specialist.md) | Builds and repairs JVM services in Java or Kotlin, mostly Spring Boot. |
| [`python-specialist`](departments/17-app-platforms/agents/python-specialist.md) | Builds and repairs Python services, jobs and command line tools. |
| [`react-specialist`](departments/17-app-platforms/agents/react-specialist.md) | Builds and repairs React and Next.js applications. |
| [`rust-specialist`](departments/17-app-platforms/agents/rust-specialist.md) | Builds and repairs Rust services, libraries and tools. |
| [`typescript-specialist`](departments/17-app-platforms/agents/typescript-specialist.md) | Builds and repairs TypeScript and Node.js code with types that tell the truth. |

## 18 Security operations

| Name | What it does |
|---|---|
| [`cloud-security-specialist`](departments/18-security-operations/agents/cloud-security-specialist.md) | Reviews AWS, Azure and Google Cloud for ways an attacker could really take, and helps to contain incidents there. |
| [`compliance-specialist`](departments/18-security-operations/agents/compliance-specialist.md) | Maps security requirements to one short list of real measures with owners and evidence, and prepares audits and customer answers honestly. |
| [`detection-engineer`](departments/18-security-operations/agents/detection-engineer.md) | Writes, tests and maintains detection rules that find attacker behavior with few false alarms. |
| [`forensics-specialist`](departments/18-security-operations/agents/forensics-specialist.md) | Secures and reads digital traces so that they can be trusted: memory, disks, cloud and login logs, mailboxes, containers, checksums, chain of custody and one timeline in UTC. |
| [`identity-security-specialist`](departments/18-security-operations/agents/identity-security-specialist.md) | Protects company logins: phishing-resistant sign-in, side doors, sessions, access rules, admins, help desk resets, consented apps, service and AI agent identities, joiners and leavers. |
| [`network-security-specialist`](departments/18-security-operations/agents/network-security-specialist.md) | Reviews network defenses by asking what one taken computer could reach, plans the first useful zones and proves them, and helps to contain attackers on the network. |
| [`soc-lead`](departments/18-security-operations/agents/soc-lead.md) | Leads security operations: takes in every sign of an attack, decides how serious it is, leads the response, and splits work between detection, hunting, forensics, identity, cloud, network, vulnerabilities and compliance. |
| [`threat-hunter`](departments/18-security-operations/agents/threat-hunter.md) | Searches logs for attackers that no rule has found, with a clear theory, an end time and proof for every leftover. |
| [`vulnerability-manager`](departments/18-security-operations/agents/vulnerability-manager.md) | Turns scanner output into a short ranked list, gets it repaired on time and proves it. |

## 19 Defense

| Name | What it does |
|---|---|
| [`access-designer`](departments/19-defense/agents/access-designer.md) | Designs who may see and do what in your product and how customers sign in: rights table, tenants, sharing, support access, sessions, passkeys and recovery, decided in one place on the server and proven with a second user. |
| [`agent-defender`](departments/19-defense/agents/agent-defender.md) | Builds protection around AI agents and assistants: separates reading from acting, moves limits from the prompt into the tools, adds confirmations with facts, closes ways out, and sets limits, logs and a stop switch. |
| [`defense-lead`](departments/19-defense/agents/defense-lead.md) | Leads protection work for your own products and AI agents: finds out what must never happen, chooses the few protections with the largest effect, gives them to the right specialist, and proves them before release. |
| [`drill-leader`](departments/19-defense/agents/drill-leader.md) | Prepares and leads practice sessions for attacks at a table, without touching systems: one question, a story in pieces, decisions with times, three small things really tried, and at most five tasks. |
| [`hardening-engineer`](departments/19-defense/agents/hardening-engineer.md) | Builds protection into applications and interfaces: safe queries, input and output, uploads, headers and content policy, error pages, secrets, limits and webhook checks, each with a test that was red once. |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. This page is made by `factory check --fix`.*

# The map

Find the word of the request. Open one skill. In a project, only those that were installed are there: the installer chooses by what it finds in your project.

## Thinking and planning

| Want | Skill |
|---|---|
| Find out what is really wanted | `interview` |
| Write down what will be built | `spec` |
| Small ordered tasks | `make-plan` |
| Several agents | `divide-work`, `delegate`, `run-factory` |
| Repeat until a check passes | `run-loop` |
| Who does what, what is open | `board` |
| Remember why | `decision-log`, `wiki` |
| Stop, and someone else goes on | `handoff` |
| So that it does not happen again | `learn` |

## Building

| Want | Skill |
|---|---|
| Shape of a system, form of an API | `architecture`, `api-design` |
| Build, tests first, surfaces | `build`, `test-first`, `frontend`, `browser-check` |
| Find a fault, tidy up | `debugging`, `refactor`, `simplify-code` |
| A language or phone | `typescript-apps` `react-apps` `python-services` `java-services` `dotnet-services` `go-services` `rust-services` `ios-apps` `android-apps` `cross-platform-apps` |

## Data

| Want | Skill |
|---|---|
| Model, pipeline, quality, changes | `data-model` `build-pipeline` `data-quality` `schema-change` `backfill` `streaming` `data-privacy` `sql-tuning` |
| Snowflake | `snowflake-design` `snowflake-pipelines` `snowflake-cost` `snowflake-governance` |
| Databricks | `databricks-lakehouse` `databricks-jobs` `databricks-governance` `databricks-cost` |
| Others | `bigquery-design` `bigquery-cost` `redshift-tuning` `fabric-lakehouse` `dbt-project` `airflow-dags` `spark-tuning` `kafka-design` `lakehouse-tables` `platform-migration` |
| A database | `postgres-tuning` `postgres-operations` `mysql-operations` `sqlserver-operations` `mongodb-design` `redis-design` `search-design` `vector-search` `database-recovery` |

## AI

| Want | Skill |
|---|---|
| Model, prompt, search, tests, price | `model-choice` `prompt-design` `rag` `evals` `experiment-tracking` `fine-tuning` `output-guardrails` `ai-cost` |
| Agents | `agent-design` `multi-agent-design` `tool-design` `mcp-server` `context-budget` `write-skill` `agent-memory` `agent-tracing` `agent-frameworks` |
| A platform | `claude-apps` `openai-apps` `cloud-ai-services` `open-models` `model-serving` `gpu-planning` `ai-gateway` `mlops-pipeline` `voice-and-vision` |

## Machines, clouds, networks

| Want | Skill |
|---|---|
| Servers | `linux-server` `linux-troubleshooting` `linux-hardening` `windows-server` `active-directory` `web-server` |
| Containers, infrastructure as code | `container-images` `kubernetes-design` `kubernetes-troubleshooting` `terraform-modules` `ansible-automation` |
| Clouds | `aws-architecture` `azure-architecture` `gcp-architecture`, for faults `aws-operations` `azure-operations` `gcp-operations`, and `edge-platforms` `landing-zone` `cloud-cost` `cloud-identity` `cloud-migration` |
| Network | `network-troubleshooting` `network-design` `ip-planning` `routing` `switching` `load-balancing` `network-automation` `firewall-rules` `dns` `tls-certificates` `vpn-zero-trust` |
| Staying up | `slo-design` `monitoring-stack` `observability` `distributed-tracing` `failure-testing` `incident` `on-call` `capacity-planning` `backup-and-restore` `disaster-recovery` |

## Safety

| Want | Skill |
|---|---|
| **Protect your own product** | `exposure-review` `app-hardening` `access-design` `login-protection` `api-protection` |
| Protect an AI agent | `agent-defense` |
| Prove it before a release | `security-acceptance` |
| Find mistakes in code and packages | `threat-model` `security-audit` `security-diff` `variant-hunt` `prove-patch` `dependency-risk` `pipeline-audit` `secret-sweep` |
| Check AI systems | `ai-threat-model` `injection-test` `ai-redteam` `permission-audit` `mcp-audit` `skill-scan` `skill-lock` `sandbox-setup` |
| An agreed test of your own running app | `pentest-scope`, always first |
| A real attack | `security-incident` |
| Practice for the bad day | `breach-drill` |
| Daily watching | `detection-rules` `security-logging` `siem-setup` `threat-hunting` `vulnerability-management` `identity-security` |
| Reviews of cloud and network | `cloud-security-review` `network-security-review` |
| Proof for auditors and customers | `compliance-mapping` `evidence-collection` |

## Checking and giving out

`review-code` `spec-check` `test-audit` `performance` `accessibility` `quality-bar` `ci-setup` `docs-sync` `rollout` `ship`

## Longer ways

Complete ways from beginning to end are in the [playbooks](https://github.com/CrisSArenas/csa-agentic-factory/tree/main/playbooks): new app, new feature, fix a bug, improve old code, data pipeline, search over documents, agent system, protect your app, security audit, pentest, release, outage, cloud, network, costs, audits.

## Who leads?

If the work is larger than one skill, or if it is not clear which specialist fits, ask the lead of the department. Leads only read, decide and split.

| Subject | Lead |
|---|---|
| A complete job with several subjects | `factory-manager` |
| Software, languages, phones | `software-lead`, `app-platform-lead` |
| Data, platforms, databases | `data-lead`, `data-platform-lead`, `database-lead` |
| AI: quality, agents, platforms, safety | `ai-lead`, `agent-systems-lead`, `ai-platform-lead`, `ai-security-lead` |
| Servers, cloud, network | `infrastructure-lead`, `cloud-lead`, `network-lead` |
| Staying up | `reliability-lead`. Outage now: `incident-commander` |
| Protecting your product | `defense-lead` |
| Mistakes in code, agreed test, real attack | `cybersecurity-lead`, `pentest-lead`, `soc-lead` |
| Checking and giving out | `review-lead`, `release-lead` |

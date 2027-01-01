# The map

Find the word of the request. Open one skill. In a project, only those that were installed are there: `factory install --detect` chooses by what it finds.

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
| Stop, and somebody else goes on | `handoff` |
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
| Snowflake | `snowflake-design` `snowflake-cost` `snowflake-governance` |
| Databricks | `databricks-lakehouse` `databricks-jobs` `databricks-governance` |
| Others | `bigquery-design` `redshift-tuning` `fabric-lakehouse` `dbt-project` `airflow-dags` `spark-tuning` `kafka-design` `lakehouse-tables` `platform-migration` |
| A database | `postgres-tuning` `mysql-operations` `sqlserver-operations` `mongodb-design` `redis-design` `search-design` `vector-search` `database-recovery` |

## AI

| Want | Skill |
|---|---|
| Model, prompt, search, tests, price | `model-choice` `prompt-design` `rag` `evals` `ai-cost` |
| Agents | `agent-design` `tool-design` `agent-memory` `agent-tracing` `agent-frameworks` |
| A platform | `claude-apps` `openai-apps` `cloud-ai-services` `open-models` `model-serving` `gpu-planning` `ai-gateway` `mlops-pipeline` `voice-and-vision` |

## Machines, clouds, networks

| Want | Skill |
|---|---|
| Servers | `linux-server` `windows-server` `active-directory` `web-server` |
| Containers, infrastructure as code | `container-images` `kubernetes-design` `kubernetes-troubleshooting` `terraform-modules` `ansible-automation` |
| Clouds | `aws-architecture` `azure-architecture` `gcp-architecture`, for faults `aws-operations` and its sisters, `landing-zone` `cloud-cost` `cloud-identity` |
| Network | `network-troubleshooting` `firewall-rules` `dns` `tls-certificates` `vpn-zero-trust` |
| Staying up | `slo-design` `monitoring-stack` `on-call` `capacity-planning` `backup-and-restore` `disaster-recovery` |

## Safety

| Want | Skill |
|---|---|
| Own code and packages | `security-audit` `security-diff` `dependency-risk` `secret-sweep` |
| AI systems | `ai-threat-model` `injection-test` `mcp-audit` `sandbox-setup` |
| Trial attack on your own system | `pentest-scope`, always first |
| A real attack | `security-incident` |
| Daily defense | `detection-rules` `vulnerability-management` `identity-security` |

## Checking and giving out

`review-code` `spec-check` `test-audit` `performance` `accessibility` `quality-bar` `ci-setup` `docs-sync` `rollout` `ship`

## Longer ways

Complete ways from beginning to end are in the [playbooks](https://github.com/CrisSArenas/csa-agentic-factory/tree/main/playbooks): new app, new feature, fix a bug, improve old code, data pipeline, search over documents, agent system, security audit, pentest, release.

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
| Safety of code, trial attack, real attack | `cybersecurity-lead`, `pentest-lead`, `soc-lead` |
| Checking and giving out | `review-lead`, `release-lead` |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

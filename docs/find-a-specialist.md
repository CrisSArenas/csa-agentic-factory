# Find a specialist

You do not need to know 187 names. Say what you want to the `start` skill, and it chooses. This page is for those who would like to look for themselves.

## "I want to build something"

| What | Begin with |
|---|---|
| A new app | Playbook [new app](../playbooks/new-app.md) |
| A screen | `frontend`, then `react-apps`, `ios-apps`, `android-apps` or `cross-platform-apps` |
| A service | `api-design`, then `python-services`, `java-services`, `dotnet-services`, `go-services`, `rust-services` or `typescript-apps` |
| A data pipeline | `data-model`, `build-pipeline`, and the specialist of your platform |
| An AI feature | `model-choice`, `prompt-design`, `evals`, then `claude-apps`, `openai-apps` or `cloud-ai-services` |
| An AI that knows our documents | `rag`, `vector-search` |
| An agent or several | `agent-design`, `tool-design`, `multi-agent-design` |
| Servers, cloud, network | `linux-server`, `landing-zone`, `network-design` |

## "Something does not work"

| Sign | Begin with |
|---|---|
| Users are affected now | `incident` |
| An error no one understands | `debugging` |
| It is slow | `performance`, for databases `sql-tuning` |
| The numbers are wrong | `data-quality` |
| The AI answers nonsense | `evals`, then `rag` or `prompt-design` |
| Cannot connect | `network-troubleshooting` |
| Pods restart | `kubernetes-troubleshooting` |
| Checks are red by chance | `test-audit`, `ci-setup` |
| Strange sign-ins, unknown files | `security-incident` |

## "How do I protect it?"

| What | Begin with |
|---|---|
| I do not know where to begin | The agent `defense-lead`, or the playbook [protect your app](../playbooks/protect-your-app.md) |
| What can strangers reach? | `exposure-review` |
| One customer must not see another | `access-design` |
| Login, second factor, password reset | `login-protection` |
| Uploads, input, headers, secrets | `app-hardening` |
| Someone calls our interface a million times | `api-protection` |
| Our AI agent reads mails and can act | `agent-defense` |
| Is it safe enough to go live? | `security-acceptance` |
| Would we know what to do in an attack? | `breach-drill` |

## "Is it good enough?"

| Question | Begin with |
|---|---|
| May this change go in? | `review-code`, for risky parts `security-diff` |
| Was everything built? | `spec-check` |
| Is our code secure? | `threat-model`, `security-audit` |
| Is our agent secure? | `ai-threat-model`, `injection-test`, `permission-audit` |
| Can I trust this skill or MCP server? | `skill-scan`, `mcp-audit` |
| Can everyone use it? | `accessibility` |
| Is the plan any good? | The agent `skeptic` |
| Are we ready for an audit? | `compliance-mapping` |

## "It costs too much"

`cloud-cost`, `ai-cost`, `snowflake-cost`, `databricks-cost`, `bigquery-cost`, `gpu-planning`. Or the playbook [cut the bill](../playbooks/cut-costs.md).

## Skill or agent?

| | Skill | Agent |
|---|---|---|
| Is | A method with steps, reference pages and examples | An expert with a role and limits |
| Use it when | You want the work done in this session | The work should run on its own, or someone else should judge it |
| Example | `review-code` | `review-lead` |

Each agent names the skills that it opens, also from other departments. With one small task you need only a skill.

## Large goals

Give them to `factory-manager`, or use `run-factory`. It divides the work, and chooses specialists from several departments. See [working with many agents](many-agents.md).

All names: [TEAM.md](../TEAM.md) and [SKILLS.md](../SKILLS.md).

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

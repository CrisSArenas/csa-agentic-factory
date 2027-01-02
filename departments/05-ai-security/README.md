# 05 AI security

Protects AI apps and agents from being tricked, misused or given too much power.

| You want to | Use |
|---|---|
| Know the risks | `ai-threat-model` |
| Test hidden instructions | `injection-test` |
| Check a skill before installing | `skill-scan` |
| Notice when a skill changes | `skill-lock` |
| Remove extra access | `permission-audit` |
| Check an MCP server | `mcp-audit` |
| Build a wall around agents | `sandbox-setup` |
| Attack your own AI product | `ai-redteam` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the ai-threat-model skill for our new feature: WHAT. It reads WHAT, and can do WHAT.

> Use the skill-scan skill. I want to install THIS SKILL. Do not run anything from it.

> Use the permission-audit skill. What could my coding agent do at worst today?

> Use the sandbox-setup skill. The agent should work alone at night.

## The agents

| Agent | Job |
|---|---|
| `ai-security-lead` | Plans the protection of AI features and agents: finds what strangers could make them do, removes the dangerous combination, orders tests, and gives an honest yes, yes with limits, or no before launch. |
| `injection-tester` | Checks the owner's AI system for hidden instructions in foreign text, with permission and harmless goals: marked test words, fake tools, all entrances, effects in the logs, causes outside the prompt, and lasting tests. |
| `mcp-auditor` | Checks MCP servers and connectors before connection and after every change: operator, tool texts, code, rights, login, data flow and silent changes, with a trial in a closed place and a register. |
| `permission-auditor` | Lists what agents, tokens, servers, hooks and pipelines can really do, compares it with what they use, narrows it without stopping work, and proves that forbidden actions fail. |
| `skill-scanner` | Checks skills, plugins, hooks, agents and rule files from outside before they are installed or updated: fetched without running, scanned, read completely, compared with their purpose, and decided with a fixed version. |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `AI-THREATS.md` | `ai-threat-model` |
| `SERVER-CARD.md` | `mcp-audit` |
| `RIGHTS.csv` | `permission-audit` |

## Install only this department

In Claude Code:

```
/plugin install csa-ai-security --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

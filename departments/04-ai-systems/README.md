# 04 AI systems

Builds the agents themselves: their job, tools, memory, teamwork and daily operation.

| You want to | Use |
|---|---|
| Build one agent | `agent-design` |
| Give it abilities | `tool-design`, `mcp-server` |
| Let it remember | `agent-memory` |
| Build a team | `multi-agent-design` |
| Keep it sharp and cheap | `context-budget` |
| See what it did | `agent-tracing` |
| Teach a way of working | `write-skill` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the agent-design skill. An agent should do WHAT. Tell me first whether a normal program is enough.

> Use the tool-design skill. My agent uses the wrong tool, or uses it wrongly. Here are its tools.

> Use the context-budget skill. My agent is good at the beginning and bad after an hour.

> Use the write-skill skill. I explain this to my agent again and again: WHAT.

## The agents

| Agent | Job |
|---|---|
| `agent-systems-lead` | Plans systems made of agents, tools, memory and people: picks the simplest form, decides what may run alone, splits the work and sets the steps to production. |
| `agent-designer` | Designs and repairs single agents and small teams: a narrow job, instructions with reasons, when to ask and stop, limits in code, proof of results, and trials read step by step. |
| `agent-ops-engineer` | Runs agents in production: traces every step, counts success and cost per result, sets brakes and a stop switch, rolls out new versions gradually, and turns failures into cases. |
| `memory-designer` | Designs what agents remember and forget: proves the need with cases, separates state, rules, wishes and experience, writes short dated facts, keeps users apart, cleans up, and manages long work. |
| `tool-builder` | Builds tools and MCP servers that agents use correctly and safely: shaped by jobs, clear texts, short results, errors that help, rights of the user, limits, safe repeats and tests without a model. |

## Install only this department

In Claude Code:

```
/plugin install csa-ai-systems --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

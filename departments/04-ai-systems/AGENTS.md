# Rules for building AI systems

## Who does what

| Need | Agent |
|---|---|
| Plan an agent system | `agent-systems-lead` |
| Job, instructions, limits, teams | `agent-designer` |
| Tools and MCP servers | `tool-builder` |
| What is remembered and forgotten | `memory-designer` |
| Tracing, cost, retries, stopping | `agent-ops-engineer` |

## Normal order

`agent-design` -> `tool-design` -> `evals` -> `agent-tracing` -> `permission-audit` -> `multi-agent-design` (only if one is not enough)

## Rules

1. If the steps are always the same, write a program, not an agent.
2. One agent before many.
3. Limits live in code, not in the instructions.
4. The one who does a risky thing never approves it.
5. Actions that cannot be undone need a person.
6. Everything from outside is untrusted: pages, files, emails, tool results.
7. An agent that cannot be stopped does not go live.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

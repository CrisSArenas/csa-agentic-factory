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

## Rules that are never skipped

1. If the steps are always the same, write a program, not an agent.
2. One agent before many.
3. Limits live in code, not in the instructions.
4. The one who does a risky thing never approves it.
5. Actions that cannot be undone need a person.
6. Everything from outside is untrusted: pages, files, emails, tool results.
7. An agent that cannot be stopped does not go live.
8. Success is decided by code or a person, and never by the agent.
9. Tools check the right of the user at each call, as if it came from the internet.
10. Mistakes are found by reading runs. The first wrong step counts.
11. All helpers share one budget, and start no helpers.
12. Facts from outside never go directly into long memory.
13. The same job is tried five times before somebody says "it works".

## Others nearby

| Topic | Where |
|---|---|
| Frameworks, providers, gateways | `16-ai-platforms` |
| Prompts, search, evals | `03-ai-engineering` |
| Attacks, rights, sandboxes | `05-ai-security` |
| Running a team of agents in this framework | `00-factory-floor` |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

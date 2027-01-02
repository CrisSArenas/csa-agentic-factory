# Rules for defense

## Who does what

| Need | Agent |
|---|---|
| Where to begin, a plan, findings to put in order | `defense-lead` |
| Code, headers, uploads, limits, things open to the internet | `hardening-engineer` |
| Roles, tenants, login, sessions, recovery | `access-designer` |
| AI agents, assistants, MCP servers | `agent-defender` |
| Practice for the bad day | `drill-leader` |

## Who else?

| Topic | Where |
|---|---|
| Searching for holes in code | `06-cybersecurity` |
| Testing AI systems | `05-ai-security` |
| Agreed tests of running apps | `07-pentest` |
| Attacks, logs, logins of staff, laws | `18-security-operations` |

## Normal order

What may never happen -> ways in -> rights -> login -> input and secrets -> limits -> proof -> practice

## Rules that are never skipped

1. Only protection. No attack steps, no working attack code, nothing against systems of others.
2. Begin with the harm, not with a tool.
3. A limit lives in code or settings. A sentence in a prompt is not a limit.
4. Each protection has a test that was red without it.
5. The one who built it does not accept it.
6. Strict settings start with "log only", and go live with a yes.
7. Tests use invented people and data, in your own copy.
8. If foreign data was visible or a hole was used: stop, save, call `soc-lead`.
9. Accepted risks have a name and an end date.
10. Say what was not looked at. No one writes "secure".

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

# 19 Defense

Builds protection into your own products, servers and AI agents, and proves that it holds. Nothing here attacks anything.

**Not sure where to begin?** Ask `defense-lead`: "Our portal starts in three weeks. What must be protected first?"

| You want to | Use | You get |
|---|---|---|
| Know what strangers can reach | `exposure-review` | One table with owner and reason, and the needless things closed |
| Make a web application robust | `app-hardening` | The six large decisions, headers, and tests that were red once |
| Decide who may see what | `access-design` | A signed table, one place for the decision, pairs of tests |
| Build or repair a login | `login-protection` | Passkeys, sessions, recovery, numbers with sources |
| Stop abuse of an interface | `api-protection` | Limits that fit, partner keys, checked webhooks |
| Protect an AI agent | `agent-defense` | A card, limits in the code, confirmations with facts, a switch |
| Prove it before the release | `security-acceptance` | 15 to 30 promises with tests, and a gate |
| Practice the bad day | `breach-drill` | Two hours at a table, and five finished tasks |

## Start here

Copy one of these:

> Use defense-lead. Make our application ready for a launch on 1 March. What may never happen: one customer sees another.

> Use the exposure-review skill. List everything of ours that is open to the internet, and who needs it.

> Use agent-defender. Our assistant reads customer emails and will soon issue refunds.

> Use drill-leader. We are 40 people and have never practised an attack.

## The agents

| Agent | Job |
|---|---|
| `defense-lead` | Finds out what must never happen, chooses a few protections, has them proven |
| `hardening-engineer` | Builds protection into code, settings and interfaces |
| `access-designer` | Rights and login for the users of your product |
| `agent-defender` | Surroundings in which a tricked agent can do little |
| `drill-leader` | Practice without touching a system |

## Scripts and forms

Plain Python without extra packages. They read files, and send nothing:

| Script or form | What it does |
|---|---|
| `exposure_diff.py` | Shows what is new, without owner, or gone |
| `headers_check.py` | Names missing and weak security headers of your own page |
| `acceptance_check.py` | Stops a release if a promise has no valid proof |
| `RIGHTS-TABLE.md`, `AGENT-CARD.md`, `DRILL.md`, `exposure.csv`, `acceptance.json` | Forms to fill in, in the folder `assets` of each skill |

## Who does the rest?

| Question | Department |
|---|---|
| Are there holes in our code? | [06 Cybersecurity](../06-cybersecurity/README.md) |
| Can our AI be tricked? | [05 AI security](../05-ai-security/README.md) |
| An agreed test of a running app | [07 Pentest](../07-pentest/README.md) |
| Someone is attacking us now | [18 Security operations](../18-security-operations/README.md) |

## Install only this department

In Claude Code:

```
/plugin install csa-defense --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

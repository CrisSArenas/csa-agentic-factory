# Playbook: security audit

**Result:** proven findings in order of harm, proven fixes, and an honest list of what was not reviewed.

Only for code you own or have permission to review.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Agree on the goal and the limits | `cybersecurity-lead` | Written down |
| 2 | Picture of the system and its attackers | `threat-model` | The owner agrees |
| 3 | Quick checks | `secret-sweep`, `dependency-risk`, `pipeline-audit` | Leads are collected |
| 4 | Divide the code into units | `security-audit` | Each file has a unit |
| 5 | Review the units with a [swarm](../orchestrators/swarm.md) | `code-auditor` | Each unit has a status |
| 6 | Does it use AI or agents? | `ai-threat-model`, `permission-audit` | The same |
| 7 | Disprove each finding | `verify-finding`, `finding-verifier` | confirmed, needs proof or rejected |
| 8 | Search for similar ones | `variant-hunt` | Each match has a decision |
| 9 | **Ask:** what is fixed first? | owner | Order and owners |
| 10 | Fix and prove | `prove-patch`, `patch-prover` | Five lines of real output |
| 11 | Report | `pentest-report` | "Not reviewed" has its own section |
| 12 | Make it harder to repeat | `quality-bar`, `learn` | New automatic checks |

**Found a real leaked key?** Do not wait for the report. Tell the owner now and replace it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

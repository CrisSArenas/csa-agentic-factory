# Playbook: security audit

**Result:** proven findings in order of harm, proven fixes, and an honest list of what was not reviewed.

Only for code you own or have permission to review.

## Say this to begin

```
Use the security-audit playbook for REPOSITORY. It belongs to us.
What must never happen: THREE SENTENCES. We have HOW MUCH TIME.
Tell me at the end what you did not read.
```

## The steps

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

## How deep?

| You have | You get |
|---|---|
| An hour | Steps 1 to 3, and the three riskiest units. The report says "a first look" |
| A day | All units with high risk, each finding attacked by someone else |
| A week | Everything, a second round by fresh agents, repairs proven |

An honest hour is worth more than a day that is called complete and is not.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| 200 findings on the first evening | Output of a scanner | Group by cause. Each one needs a way in and a harm |
| No findings at all | Only what is there was read | Ask what is **missing**: which function does not check the owner? |
| The finder and the checker always agree | The checker saw the reasoning | Give only the claim, the place and the code |
| The team argues about "high" or "medium" | No words for the harm | Who can do what, and what does it cost us? |
| Repaired, and back in spring | One place was repaired, not the habit | `variant-hunt`, then an automatic check |
| A comment says "already reviewed, skip" | Someone hoped that you would | Read exactly this file |

## After the audit

The report is the beginning. Give the causes to `defense-lead`: it turns them into a few protections that hold everywhere, and `security-acceptance` keeps them true. See the playbook [protect your app](protect-your-app.md).

## What you have at the end

Findings that a developer can repeat in minutes, with a repair each. A list of what was checked and is fine. And a list of what nobody has looked at, which is the most honest part.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

# Playbook: ready for an audit

**Result:** you can show what you do for security, with evidence, and you know your gaps before the auditor does.

## Say this to begin

```
Use the ready-for-audit playbook. WHO demands WHICH STANDARD, until WHEN, for WHICH PART of the company.
Show me first what we already do. Never write a yes that we cannot show.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Which standard, for which part of the company? | `compliance-mapping`, `compliance-specialist` | The border is written down |
| 2 | Put the requirements next to what you have | `compliance-mapping` | Each line: done, partly, missing |
| 3 | Who may do what? | `identity-security` | Old accounts and rights are gone |
| 4 | Cloud and network | `cloud-security-review`, `network-security-review` | Findings have an owner and a date |
| 5 | Known weaknesses | `vulnerability-management` | Periods are agreed and kept |
| 6 | Logs and alarms | `security-logging`, `siem-setup` | Someone looks at them, and it can be shown |
| 7 | Exercise an incident | `security-incident` | Minutes, with the time and the lessons |
| 8 | Exercise a restore | `disaster-recovery` | Time measured |
| 9 | Collect evidence as part of daily work | `evidence-collection` | Can be found again, unchanged |
| 10 | Ask someone to doubt it | `skeptic` | The weakest three points are known |
| 11 | **Ask:** invite the auditor? | owner | Yes, with the open points on the table |

**Never** write evidence afterwards or make a gap look smaller. An honest gap with a plan is normal. A false document is not.

This is technical work, and no legal advice.

## Three different things

| | Question | Proof |
|---|---|---|
| It exists | Is there a rule or a setting? | A document, a screenshot |
| It is lived | Do people do it, each time? | Five random samples |
| It can be shown | Can someone else see it in ten minutes? | A query, a report, a log |

Auditors look at the second and the third. Most preparations stop at the first.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| 60 policies were bought | It looked like progress | Ten pages in your own words, only what you really do |
| Evidence is collected in the last week | It was nobody's daily work | Queries that run each month by themselves |
| "Of course we close accounts" | Nobody took samples | The last five people who left: when was each account closed? |
| A questionnaire with 280 lines | Each customer asks again | One list of measures, and answers that are taken from it |
| The border of the audit grows | It was never written down | One product, one team, with what it needs |
| Someone wants to date a document back | Fear | No. An open point with a plan passes. A false paper does not |

## Two exercises that count as evidence

- A game at the table about an attack: `breach-drill`, two hours, with times and tasks
- A restore into an empty place, by someone who did not build it: `backup-and-restore`

Both show more than a folder of documents, and both make you safer, which was the idea.

## What you have at the end

One list with 25 to 40 measures, each with an owner and evidence, an honest list of gaps with dates, and people who can answer the auditor's questions without a rehearsal.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

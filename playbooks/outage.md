# Playbook: something is down

**Result:** users can work again, no damage is left behind, and it will not happen again in the same way.

## Say this to begin

```
Use the outage playbook. Since TIME, WHO cannot WHAT. Message: EXACT TEXT.
Last change: WHAT, WHEN. Do not change anything yet. First tell me how bad it is and how we limit it.
```

**Files with strange endings, unknown accounts, a demand for money?** Then it is not an outage. Disconnect the network, do not switch off, and open `security-incident`.

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | What is broken, for whom, since when? | `incident`, `incident-responder` | One sentence and a level |
| 2 | Attack or stolen data possible? | `security-incident` | Yes: it leads from here, and nothing is cleaned up |
| 3 | What has changed in 24 hours? | `incident` | A list with times |
| 4 | **Ask** the lead, then limit the harm | `incident` | The sign is normal again |
| 5 | Tell the users, with the time of the next message | `incident` | Sent |
| 6 | Look in the right place | see below | The cause is proven |
| 7 | Damaged or missing data | `database-recovery` | Listed, repaired, checked by a second person |
| 8 | Repair it properly | `debugging`, `ship` | A test was red before and is green now |
| 9 | Review without blame | `incident`, `learn` | Three to five improvements with an owner |

| The sign | Open |
|---|---|
| Names are not found, connections hang | `network-troubleshooting`, `dns` |
| Certificate has ended | `tls-certificates` |
| Server full or slow | `linux-troubleshooting` |
| Pods restart | `kubernetes-troubleshooting` |
| Database slow or locked | `postgres-tuning`, `mysql-operations`, `sqlserver-operations` |
| Nobody knows which service | `distributed-tracing` |

**First limit, then search.** Going back to the last good version is nearly always quicker than the best idea.

## The first ten minutes

| Minute | Do |
|---|---|
| 0 | Write down the time. One person leads, and does not type |
| 2 | One sentence: who cannot do what, since when, is it growing? |
| 4 | What changed in the last 24 hours? Releases, settings, certificates, providers |
| 6 | Can we go back? If a change fits, this is almost always the quickest way |
| 8 | Save logs and the state **before** any restart |
| 10 | First message to the people affected, with the time of the next one |

## A message you can use

> Since 9:40, many customers cannot pay. Ordering still works, and your cart is kept. We know where it is and are working on it. Next message at 10:30, also if there is nothing new.

No guesses about the cause, no blame, no promise of a time that you do not know.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| Five people change five things | Nobody leads | Stop. One leads, one types, all changes are said aloud first |
| An hour of searching, users still wait | The cause is more interesting than the harm | Limit first: back, off, or around it |
| The restart helped, and it is back at 14:00 | The traces were lost | Next time save first. Now: what fills up in four hours? |
| It is over, and nobody knows why | The pressure is gone | Keep it open until the cause is one sentence |
| Support hears it from customers | No one has the voice role | Name a person for messages, at once |

## Afterwards

Repaired is not finished. Which orders, mails and rows are missing or double? Then a review within five days, without names as a cause, and at most five improvements with an owner.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

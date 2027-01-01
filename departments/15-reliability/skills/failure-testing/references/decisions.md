# Failure testing decisions

## Test environment or production?

| | Test | Production |
|---|---|---|
| Finds | Wrong settings, missing patience, missing alarms | Real load, real data, real other systems |
| Risk | Almost none | Real |
| When | Always first | When test has passed twice, and the harm can be limited |

Many things never need production. And some honest words: an experiment in production without a limit of harm is an outage with a plan.

## How large?

```
one copy of many -> one node -> 1% of the users -> one zone -> a region
```

One step for each time. Going on only if it was boring.

Limit for stopping, before you begin: "if more than 0.5% of the requests fail for one minute". Let a machine do it, if the tool can.

## Which tool?

| | For |
|---|---|
| By hand: `kubectl`, `tc`, `kill`, Toxiproxy | The first year |
| AWS Fault Injection Service, Azure Chaos Studio | In this cloud, with a stop by alarm |
| Chaos Mesh, LitmusChaos | Kubernetes, as files in git |
| In the code: a flag that makes a call slow or fail | Exact, for one user only. Protect it well |
| Gremlin, Steadybit | Larger companies, rights, reports |

Beginning with the tool is the wrong end. The sentence is the beginning.

## A game day

Half a day, twice a year.

| Time | |
|---|---|
| 9:00 | Goal, roles, stop, what is not touched. The lead knows the faults, the others don't |
| 9:30 | Fault 1, easy. Does the alarm come? Who leads? |
| 10:15 | Talk, 15 minutes. What surprised you? |
| 10:30 | Fault 2, of the kind "slow" |
| 11:30 | Fault 3, two things together, or without the expert |
| 12:15 | Tasks. At most five |

Invite: support, product, a new colleague. The new one asks the best questions.

## By itself?

What passed twice belongs into the normal run: in the pipeline for each release (a copy dies under load), each week in test, each month in production in working hours. It is like a test: if it is red, it is repaired.

## When is a system ready for it?

| Needed | If not |
|---|---|
| The number of the users is measured | First `slo-design` and `monitoring-stack` |
| Somebody can go back quickly | First this |
| Known weaknesses are repaired | You don't need an experiment to see what you know |
| A backup was restored | `disaster-recovery` first |

## How do I convince the boss?

Not with the word "chaos". But: "We pay 900 a month for the second database. I want to see, on Tuesday at 10:00 with a stop button, that it works. Otherwise we find out on a Saturday."

## Checked

Checked on 2027-01-01: [principles](https://principlesofchaos.org/). The rest is our own advice.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

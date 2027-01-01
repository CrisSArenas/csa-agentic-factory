# Shapes

## From simple to dear

| Shape | Good if | Price |
|---|---|---|
| One program, one database | Almost always at the beginning | Discipline inside |
| **One program with modules** | Several subjects, up to 20 or 30 people | Borders must be checked by a machine, otherwise they melt |
| The same, plus workers | Long work, mails, files | A queue |
| One service cut out | One part has **other** needs: much load, other language, other safety | Network, releases, traces |
| Several services by teams | Teams hinder each other | Platform team, contracts, much experience |
| Events between all | Many want to know what happened | Order, doubles, old events, difficult to follow |

Go one step up only if the present one hurts, and you can say with a number where.

## Good reasons for an own service

- Scales quite differently: 100 times the load of the rest
- Must live if the rest is dead, or the other way round
- Other safety: card data, keys
- Another team, other rhythm of releases
- Bought, or in another language for a good reason

Not: "cleaner", "modern", "so that one can reuse it".

## How data travel

| | Use | Look at |
|---|---|---|
| Ask directly | The answer is needed now | If B is gone, A is gone too |
| Send an event | Others shall know of it, later is fine | May come twice, in another order |
| Copy by night | Reports | Old by a day, and that is mostly fine |
| Common table | Never between two owners | |

Event and database together: first into an own table in the same transaction (outbox), then send. Otherwise one of both gets lost.

## Long actions over several parts

Order: reserve, pay, send. There is no common transaction. So steps with a **counter-step** for each: pay back, release. And a job that finds and finishes what has got stuck. A state that one can see: `reserved, paid, sent, cancelled`.

## What does one take?

| Question | Start with |
|---|---|
| Database | One relational one |
| Search | That of the database, up to some hundred thousand texts |
| Cache | None |
| Queue | A table, or the one of the cloud |
| Login | Bought, or a known library. Never own cryptography |
| Files | Object storage |
| Running | One container service. Not Kubernetes for five programs |
| Language | The one that the team knows |

## Modules that stay modules

Own folder, one public entrance, own tables with a common beginning of the name, and a check in the pipeline: nobody imports from the inside of another one. Later, a module can become a service in weeks. A tangle cannot.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Migration decisions

## Which way for which application?

Ask in this order, and stop at the first yes:

1. Did nobody use it for 90 days, and no law demands it? **Switch off.**
2. Is there a service that does this, and the process can adapt? **Buy.** Files, mail, tickets, time recording.
3. Will it be replaced within a year anyway? **Keep, or move as it is.**
4. Is the date near? **Move as it is**, and change one thing at most.
5. Can one piece go into a managed service, without changing code? **Small changes.** Mostly the database.
6. Does it bring money, changes often, and its form disturbs? **Build new**, in small parts. See `platform-migration` for the pattern: new beside old, one function after the other.

A normal result for 100 applications: 15 off, 10 bought, 10 kept, 30 as they are, 30 with small changes, 5 new. These are rough values from experience.

## Which order?

| Points for early | Points for late |
|---|---|
| Few connections | Many |
| Owner wants it | Owner is against it |
| Small harm | Money, patients |
| Has something that later ones need | Something old without support |

Two exceptions: what has the most difficult **unknown** gets a trial early (only the trial). And the largest data begins copying early.

## How long may it stand still?

| Allowed | Way |
|---|---|
| A weekend | Stop, copy, start. The simplest and safest. **Ask for it first** |
| Some hours | Copy before, only the changes in the night |
| Minutes | Replication, then switch over |
| Nothing | Both at the same time. Very expensive. Is it really needed? |

Most "may never stand still" become "Sunday from 4 to 8 is fine", when the price of both is beside it.

## Tools

| For | |
|---|---|
| Inventory | Discovery tools of the providers, flow logs, your monitoring |
| Servers as they are | AWS Application Migration Service, Azure Migrate, Google Migrate to Virtual Machines. They copy continuously, and test starts do not disturb |
| Databases, same kind | Replication of the database itself |
| Databases, other kind | Migration service, **and** translating code: the real work |
| Files | DataSync, AzCopy, Storage Transfer Service, `rclone` |
| Large amounts | Devices by mail, if the line needs more than about two weeks |

## From one cloud to another

Programs in containers and PostgreSQL: weeks. What binds you: identity and rights, queues, functions, own databases (DynamoDB, Cosmos DB, Spanner), logs and alarms. Count these, and not the servers.

Traffic out costs. But: the providers have offers for leaving, and in the EU the Data Act gives rights for switching. Ask in writing, before the first terabyte.

## Back to your own house?

Sometimes right: constant load, much traffic, special hardware. Calculate all: people, two places, hardware every five years, backup, the time of the move. And what you will miss: each managed service becomes your own work.

## Who works on it?

A small fixed team for base and tools, and the **owner of each application** for theirs. Moved by others, and then thrown over the fence: then nobody knows it. Plan for: learning, night work, holidays. And nothing else new at the same time in this application.

## Checked

Checked on 2027-01-01: [the seven ways (AWS)](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html), [Application Migration Service](https://docs.aws.amazon.com/mgn/latest/ug/what-is-application-migration-service.html), [EU Data Act](https://digital-strategy.ec.europa.eu/en/policies/data-act).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

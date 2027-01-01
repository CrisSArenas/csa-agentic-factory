# Disaster recovery decisions

## Four levels

| Level | Back after | Lost | Costs about | For |
|---|---|---|---|---|
| 1. Backup elsewhere, build new | 1 to 5 days | Up to a day | +5% | Most things |
| 2. Data are copied all the time, machines are off or exist as code | 1 to 8 hours | Minutes | +15 to 25% | Important |
| 3. Small copy runs, is made larger | 10 to 60 minutes | Seconds to minutes | +30 to 50% | Very few |
| 4. Both work all the time | Below a minute | Almost none | +100% and much more work | Payment networks |

(Rough values.) Times are only true if they were **measured**.

A level counts only if everything below has it too. A program on level 3 with a login on level 1 is level 1.

## Against what does it help?

| | Region gone | Attack | Provider gone |
|---|---|---|---|
| Second region, same account | Yes | **No** | No |
| Replication | Yes | No: copies the encryption in seconds | No |
| Backup that cannot be deleted, other account | Yes | **Yes** | No |
| Backup at a second provider, plus code | Yes | Yes | **Yes** |

Whoever can pay only one: the last one. Slow, and helps against all three.

## Switch by itself, or by hand?

By itself inside of a region: yes. Between regions: **a person decides**. Reasons: a wrong alarm moves the whole company. Half an outage is frequent: both sides believe that they are the right one, and data exist twice. So one button, tried, and one person who may press it, with a deputy.

Rule for the decision, in writing before: "If the region does not work for 30 minutes, and the provider names no time, we switch."

## The way back

Forgotten in almost every plan. Data were written in the second place. How do they come back? When? It is a second move, with a runbook. Mostly on the next quiet weekend.

## The provider closes the account

It happens: payment failed, an automatic suspicion, a dispute, a stolen account.

- Account belongs to a **group**, with a second way of payment, and a support contract with a telephone number
- Domain and DNS at another provider than the servers
- Code, images, backups, secrets: one copy outside
- Could you start the three most important things elsewhere within a week? Try it with one

## SaaS

CRM, accounting, tickets, office: their failure hurts as much. For each: export each week into your own storage, how do we work without it for two days, what does the contract say about the end?

## People

For each important task: two can do it, one of them not in the same car. Not written as a duty, but tried: the first one is on holiday, and is **not** called.

## What is asked by others?

| | |
|---|---|
| ISO 22301, ISO 27001 | A plan, tests, improvement |
| NIS2, DORA (finance in the EU) | Duties for continuity, tests, suppliers, reports |
| Customers | Numbers in the contract. Only promise what was measured |

What applies to you is for your lawyer to say.

## Checked

Checked on 2027-01-01: [guide for planning (NIST SP 800-34)](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final), [NIS2](https://digital-strategy.ec.europa.eu/en/policies/nis2-directive).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

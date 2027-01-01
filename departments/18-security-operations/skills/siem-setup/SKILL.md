---
name: siem-setup
description: "Plans, builds and repairs the central place for security logs and alerts: choice of product, sources in order, fields, cost by volume, retention, alert handling, automation and people, with Microsoft Sentinel, Splunk, Elastic, Google SecOps, Wazuh or others. Use for a first SIEM, moving between SIEMs, ingestion cost, missing or late logs, alert overload, SOAR playbooks, or the question of an own SOC or a service provider."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# SIEM setup

A SIEM is a room where all logs come together, and a person who looks. Companies buy the room, and forget the person. So the first question is not "which product?", but "who looks at it on Saturday evening?" If nobody does, a service provider with people is worth more than each product.

## When to use

- A first SIEM, or a new one
- It costs too much, and finds nothing
- Logs are missing, or come too late
- Too many alarms, nobody gets through
- Own team or service provider?
- For what to log: `security-logging`. For rules: `detection-rules`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Comparing, calculating, trials with invented data | Contracts, sending real logs to a new provider or country |
| | Actions that run by themselves |

The SIEM knows everything about your company: second factor, few administrators, own logs about who searches for what.

## Steps

### 1. Who looks, when?

| People for it | Realistic |
|---|---|
| 0 to 2, beside other things | Service with people (MDR), day and night. Own EDR and login protection |
| 3 to 6 | Own work in the day, service at night |
| 8 to 12 and more | Own team around the clock |

### 2. Which questions?

The ten from `security-logging`, and the first 20 rules from `detection-rules`. They decide about sources.

### 3. Volume and price

Count for a week, before you ask for an offer: GB a day for each source, and peak. Then with growth for three years. Most products are paid by volume, others by machines or computing. [Decisions](references/decisions.md).

### 4. Two stores

Quick and dear: what rules ask for, 90 days. Cheap: everything that is only needed in a case, 12 months and more. Decide for each source.

### 5. First five sources

Login service, administration of the cloud, mail, EDR, VPN. Each one is ready only when: lines arrive within 5 minutes, fields are translated, a rule was triggered on purpose, silence rings. **Then** the next one.

### 6. One form

ECS, OCSF or the one of your product. Translate at the entrance. Own fields into a list in git.

### 7. Way of an alarm

```
rings -> somebody takes it -> looks (steps) -> harmless / real / unclear -> closed with a reason, or security-incident
```

With times: taken within 15 minutes, decided within an hour. And four words for closing: real, harmless but rightly found, rule is wrong, test.

### 8. What a machine can do

First **collecting**: who is it, which device, what else today? That saves half of the time. Then actions that can be taken back: end a session, isolate a laptop. Deleting and closing servers: a person.

An AI that looks at alarms first is useful for summaries. But: logs contain text of attackers. It may have no rights to act by itself, and samples are checked. See `injection-test`.

### 9. Numbers for each week

Time until taken, until decided. Share of real ones. Ten loudest rules. Sources that were silent. Alarms for one person and shift: above about 20 that must be looked at, quality falls.

### 10. Prove it

Once a quarter a played attack, unannounced for those who look (the lead knows it). When was it seen, by which rule, what was done?

## Done when

- The played attack was seen, and the right person had it within an hour
- Each source has an owner, and rings when it is silent
- Price for a month is known, and within 10% of the plan
- Nobody has more alarms than they can look at

## Common mistakes

- Connecting 60 sources in the first month.
- 400 rules of the maker, switched on.
- A project of 18 months, and the first alarm after 15.
- The cheapest offer, and logs for 7 days.
- SOAR with 40 flows, before the first ten alarms were handled well by hand.
- A service provider that only forwards mails.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Products, price models, service provider, moving |
| [references/failures.md](references/failures.md) | Late, missing, too much, too dear |
| [references/example.md](references/example.md) | The first 90 days of a small company |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

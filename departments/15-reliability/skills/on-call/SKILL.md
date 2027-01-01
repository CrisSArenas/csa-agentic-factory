---
name: on-call
description: "Sets up and improves on-call and incident handling: rota, handover, runbooks, severity, roles, status updates, escalation, and reviews without blame. Use when a team starts night duty, for exhausted people, too many pages, missing runbooks, chaos in an outage, who decides in an incident, customer messages during an outage, or writing and following up a postmortem."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# On-call

On-call works when a tired person at 3:00 can do the right thing with a short page, and sleeps the next nights. It fails when heroes carry it. So three things belong together: few alarms that are real, a page that helps, and time in the daytime to remove the causes.

## When to use

- A service gets users, and somebody must be there
- People are tired, or leave the group
- In an outage, all talk and nobody decides
- Writing runbooks, severity, messages for customers
- The review after a fault
- For an outage that is going on **now**: `incident`. For attacks: `security-incident`

## Safety first

Plans, pages and reviews are free. Messages to customers, and changing who is called, need a yes. On-call is working time in many countries: contract, rest time and pay are decided by the employer with the law, and not by this skill.

## Steps

### 1. Must it be at night?

What does an hour cost at night? Internal tool: answer in the morning. Honest and cheap. Only what really hurts wakes somebody.

### 2. Who?

Those who build it also answer. At least **six** people for one week each, better eight. Or two places of the world that share the day. Below four, it breaks people: then outside of working hours only the most important one, or together with another team.

### 3. First and second

First answers within 5 minutes, or 15 if this is fine for the service. Then the second. Then the leader. By itself, by the tool, and not by asking in the chat.

### 4. Limit

At most **two** real cases in a shift of 12 hours on average. Above that: the cause has priority over new features, next week. Count it, and show it each month.

### 5. A page for each alarm

Template in [runbooks](references/runbooks.md): what does it mean for the user, how do I look, what do I do first, when do I call somebody, how do I go back. Somebody who does **not** know the service tries it in the daytime.

### 6. Before the first shift

Accompany twice, once with somebody beside. Access tried, from home. A game: a fault is acted, 45 minutes.

### 7. In the case

Three roles, also if one person has two at first:

| Role | Does | Does not |
|---|---|---|
| Lead | Decides, asks, gives tasks, keeps the time | Type |
| Hands | Search and repair | Write to customers |
| Voice | Messages inside and outside, each 30 minutes | Guess |

First **make the pain smaller** (go back, switch off, redirect), then search for the cause. Write down with the time what is done.

### 8. Handover

15 minutes, each week, the same day: open cases, what was strange, what is planned, which alarm was useless.

### 9. Afterwards: rest, and learning

After a night with work: later start, or free. Within five working days a review for each larger case. Without blame: **how could a sensible person do this, with what they knew?** See [reviews](references/reviews.md).

### 10. Look each month

Number of cases, at night, real or not, time until somebody answers, until it is smaller, open tasks from reviews. One thing is improved.

## Done when

- Somebody new could solve a case at 3:00 with the page only. Tried
- Below two cases for each shift, over a month
- In the last game, after five minutes everybody knew who decides
- Tasks from reviews have an owner and a date, and 80% are done in time

## Common mistakes

- The same expert is called "only quickly", without being on duty.
- Alarms as a mail.
- Runbook: "restart, and look". Look at what?
- 20 people in the call, and nobody leads.
- "We are looking into it", for three hours.
- A review that ends with "be more careful".

## Files

| Open | When |
|---|---|
| [references/runbooks.md](references/runbooks.md) | Template, good and bad, severity, messages |
| [references/reviews.md](references/reviews.md) | The talk after a case, and tasks that are really done |
| [references/failures.md](references/failures.md) | The group gets tired, cases get chaotic |
| [references/example.md](references/example.md) | 11 cases in a week became one |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

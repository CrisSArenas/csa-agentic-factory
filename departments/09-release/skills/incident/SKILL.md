---
name: incident
description: "Leads through a live failure in the right order: size it, one lead, limit the damage before looking for the cause, honest messages at fixed times, a written timeline, proof that it is over, repair of damaged data, and a review without blame that prevents the repeat. Use when production is broken, slow or wrong, when data is lost or wrong, or right after a release that harms users."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Incident

In an incident, two wishes fight with each other: **understanding** and **stopping it**. Engineers want to understand. Users need the second one. So first you stop the harm, even if you do not yet know why it happened. Then you look for the cause. Keep the traces while doing so, or there is nothing left to understand.

## When to use

- Users cannot do something, or get something wrong, now
- Data is lost, doubled or visible to the wrong people
- After a release, something is clearly worse

Suspected attack or stolen data: `security-incident` leads. Only a bug without harm: `debugging`. Duty plans and alarms: `on-call`. Restoring from a backup: `backup-and-restore`.

## Safety first

Under stress, people delete the wrong thing. So: two people for everything that deletes or overwrites, and each command is said or written before it is run. Save logs and the state before you restart. An agent proposes, and the lead decides. Without a clear order in this incident, an agent changes nothing in production.

## Steps

### 1. Name and size (5 minutes)

What is broken, for whom, since when, is it growing? One level:

| Level | Meaning | Reaction |
|---|---|---|
| 1 | Main thing impossible for many, data at risk | Everything else stops, at night too |
| 2 | Important part broken, or a few customers completely | Now, in working hours and by duty plan |
| 3 | Annoying, there is another way | Today, as a normal task |

In doubt the higher one. Lowering is easy.

### 2. Roles

**Lead:** decides, does not type. **Technician:** works. **Speaker:** informs. Alone? Then say aloud which role you have at the moment. Open one place for everything, and write with the time.

### 3. What has changed?

Release, setting, switch, certificate, outside service, amount, date. Most failures follow a change. List the changes of the last 24 hours with the time.

### 4. Limit it

Choose what is quick, can be undone, and was tried before:

```
take back the change > switch off the function > other way around > more resources > repair forward
```

Ways in [limiting](references/limit.md). Note what you do, and what you expect of it. No effect after the expected time: take it back, next one.

### 5. Say it

First message within 15 to 30 minutes, then at the time you promised, also if there is nothing new. Texts in [messages](references/messages.md).

### 6. Is it over?

The sign is normal again, **and** somebody has done the main task by hand, **and** it stays calm for a time. Then give the all-clear.

### 7. Clean up the damage

Which orders, mails, data sets are missing, double or wrong? A list, a repair, a check by a second person. This part is often forgotten.

### 8. Cause

Now in peace, with `debugging`. Not one cause, but a chain: what made it possible, what started it, why did nobody notice it earlier, why did it take so long?

### 9. Learn

Within five working days: timeline, chain, what helped, three to five improvements with owner and date. No names as a cause. Template in [review](references/review.md).

## Done when

- The sign is normal, and the users know it
- Damaged data is repaired or listed
- The review is written, and each improvement has an owner and a date
- Temporary things are gone: switched-off functions, special rights, larger machines

## Common mistakes

- Searching for the cause for an hour, when going back takes four minutes.
- Five people do five things at once.
- Restarting before the logs are saved.
- Silence, or "we are on it" for the third time.
- "Human error" as the cause.
- 14 improvements, and none gets done.

## Files

| Open | When |
|---|---|
| [references/limit.md](references/limit.md) | Ways to stop the harm, with dangers |
| [references/messages.md](references/messages.md) | Texts for users, team and owner |
| [references/review.md](references/review.md) | Review without blame, template |
| [references/failures.md](references/failures.md) | Nothing helps, unclear, alone, outside service |
| [references/example.md](references/example.md) | Checkout is down for 31 minutes |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

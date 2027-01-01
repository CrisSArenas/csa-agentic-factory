---
name: threat-hunting
description: "Searches logs for attackers that no rule has found: theories, where to look, queries for rare things, long-lived access, misuse of real accounts and tools, and turning finds into rules. Use for a planned hunt, after news about a new attack method or supplier breach, to check indicators across past logs, when something feels wrong without an alert, or to find out what you would not see."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Threat hunting

Rules find what somebody has thought of before. Hunting is thinking: "If I were inside, what would I do, and what would it look like here?" A hunt has a question, an end time, and always a result, also if nobody is found: you then know what is normal, what you cannot see, and mostly have repaired three things.

## When to use

- Two to four planned days each month
- A new method or a hacked supplier is in the news
- Somebody has a bad feeling, and no alarm
- After an incident: is somebody else there?
- Writing a rule for something known: `detection-rules`. Something is found: `security-incident`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading central logs of your own organization | Collecting from machines of people, mailboxes |
| | Touching anything that looks like a find. First the lead |

Searching needs a purpose: it is about attackers, and not about the work of colleagues. What you see of private things, stays with you.

## Steps

### 1. A theory

> If somebody has taken over an account of IT, they will look for passwords in our wiki. I would see: one account with many searches for "password", "vpn", "key" within an hour.

Good theories come from: own last incidents, attacks in your industry, your crown jewels, changes of the last weeks. Not from a list of 600 techniques.

### 2. Is it visible?

Which log, how far back, which fields? If not visible: result number one. Write the task, take another theory.

### 3. What is normal?

First without a filter: how often does this happen, by whom, when? 20 minutes here save hours.

### 4. Ask

From wide to narrow. Patterns in [queries](references/queries.md): rare, new, first time, too regular, wrong order, wrong time.

### 5. Look at each rest

Ten to thirty things remain. For each: harmless explanation, and **how would I prove it?** Ask the owner by telephone. "That is surely the backup" is no proof.

### 6. Stop in time

At most one to two days for one theory. Then write, also if nobody was found.

### 7. Found something?

Don't click, don't log in, don't delete. Save the lines, tell the lead: `security-incident`.

### 8. Make something lasting of it

| Result | Becomes |
|---|---|
| Good query, few hits | A rule |
| Not visible | A task for `security-logging` |
| Bad habit (passwords in the wiki) | A task for the team |
| Strange, and harmless | A line in "what is normal here" |

### 9. Write a page

Theory, sources, time, queries, what was looked at, result, **what we could not see**, tasks. The next person repeats it in an hour.

## Done when

- The theory is answered: seen, not seen in these logs, or not visible
- Each rest has an explanation with proof
- At least one thing is better afterwards: rule, log, or setting
- The page exists

## Common mistakes

- "I look a bit around." Without a theory, one finds what one already knows.
- Only searching for addresses from a list.
- Seeing nothing, and writing "we are clean".
- Falling in love with a theory.
- Three days for an account that was the printer.
- Keeping finds for yourself until you are sure.

## Files

| Open | When |
|---|---|
| [references/hunts.md](references/hunts.md) | Twelve ready theories, with what to look for |
| [references/queries.md](references/queries.md) | Patterns for finding rare things |
| [references/failures.md](references/failures.md) | Hunts that bring nothing, wrong conclusions |
| [references/example.md](references/example.md) | A regular visitor |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

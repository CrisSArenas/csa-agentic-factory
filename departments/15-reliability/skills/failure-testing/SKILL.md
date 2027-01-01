---
name: failure-testing
description: "Breaks things on purpose, in a small and safe way, to find out if a system really survives what it promises: lost machines, slow services, full disks, wrong answers, failovers. Use for chaos engineering, game days, testing failover, retries, timeouts and alerts, before calling something highly available, or after an outage that a fallback should have prevented."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Failure testing

Each system has parts that are only used when something breaks: the second database, the retry, the alarm, the page for the night. So nobody knows if they work, until the worst moment. Failure testing uses them on purpose, on a Tuesday at 10:00, with coffee and everybody awake.

## When to use

- "We are highly available." Shown when?
- Before the first large customer, after a change of the architecture
- After a fault in which the plan B did not work
- A game day for the team
- For load: `capacity-planning`. For restoring everything: `disaster-recovery`

## Safety first

| Free to do | Needs a yes in writing |
|---|---|
| Thinking it through on paper | Each experiment in a shared environment |
| Experiments on your own computer | **Everything** in production: what, when, how large, who stops it |

Five conditions. One is missing: do not begin.

1. You believe that it will **hold**. If you already know that it breaks, repair it first
2. The harm is limited: one copy, 1% of the users, test data
3. There is a stop, and it was tried. It works also if the ill part does not answer
4. Somebody watches the numbers of the users
5. Support and on-call know about it

Never with: systems of others, data that cannot be restored, medical or safety systems in use, the last day before a holiday.

## Steps

### 1. What must go on?

One number of the users: orders each minute, share of good requests. This is the measure. Not "the pod came back".

### 2. Collect what can break

Walk along the picture of the system. For each part and each **arrow**: gone, slow, wrong answer, full. List with examples in [experiments](references/experiments.md). Old incidents are the best source.

### 3. First on paper

An hour with the team: "The cache is gone. What happens?" Each one writes **alone** what they believe. Different answers are the first find. Half of the weaknesses are found here, without breaking anything.

### 4. Choose

Probability x harm. And what is unknown. Begin with: a copy dies, a database switches over, a service that we need is **slow**. Slow is worse than dead, and almost never tried.

### 5. Write the sentence

> If **one of three copies of the cart** disappears, **more than 99.9% of the requests** stay good, and the alarm **does not** ring, because within **30 seconds** a new one is there.

With numbers. Otherwise, everything is a success afterwards.

### 6. Test environment first

Then production, if the test environment is different in the important points: load, data, settings. It mostly is.

### 7. Do it

Announce, write down the normal numbers, begin small, one thing at a time. Look for as long as you wrote down. Stop if: the number of the users falls below the limit, something unexpected happens, or somebody has a bad feeling.

### 8. Restore and look

Everything as before? Also an hour later: lines, caches, doubles, missing data.

### 9. Write it down

Expected, seen, difference, task. A wrong expectation is a **good** result. It was cheap.

### 10. Again, by itself

After the repair the same again. What passed twice by hand runs each week in the pipeline, or each month in production.

## Done when

- The sentence from step 5 is answered with numbers
- Each difference has a task with an owner
- After the repair, it was repeated
- Alarm, page and people were tested too, and not only the machines

## Common mistakes

- Killing machines at random in the first week, because a large company does it.
- Only testing "gone". Real life is "slow" and "half".
- Nobody looks at the users. The system "survived", and 4,000 orders are missing.
- A stop that needs the system that is broken.
- Finding things, and not repairing them.

## Files

| Open | When |
|---|---|
| [references/experiments.md](references/experiments.md) | Ideas with command, expectation and way back |
| [references/decisions.md](references/decisions.md) | Where, how large, tools, game day |
| [references/failures.md](references/failures.md) | What is mostly found, and experiments that went wrong |
| [references/example.md](references/example.md) | The switch-over that took 9 minutes |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

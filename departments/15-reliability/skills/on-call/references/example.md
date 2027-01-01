# Example: 11 cases in a week became one

*Made up. The arithmetic is real.*

## 1. Four people, and one has had enough

A team of four, each one a week, each fourth week. In the last quarter: 143 alarms in 13 weeks = 11 a week. 58 at night. Jonas writes: "After this shift I am out."

## 2. Counting, one afternoon

All 143, in a table: what, when, what was done?

| Kind | Number | Done |
|---|---|---|
| Queue for mails is long | 49 | "Waited. Went away" |
| Service `import` does not answer | 38 | Restarted |
| Disk of the build server | 21 | Deleted something |
| Certificate test | 9 | Nothing. Wrong test |
| Real cases | 26 | |
| **Sum** | 143 | |

117 of 143 (82%) brought nothing that could not wait until the morning, or that a machine could do.

## 3. Two weeks, three people, only this

| Kind | Cause | Repair |
|---|---|---|
| Queue | The newsletter, each time. 200,000 mails | Alarm by **age** of password mails, in an own queue. Newsletter may take hours |
| `import` | A leak. Full after about 50 hours | Found in a day. In two years of restarts, nobody had looked |
| Build server | No cleaning | Timer. Not an alarm at night at all |
| Certificate | Asks an old address | Deleted. A new test for all certificates |

The product manager asked what these two weeks cost. Answer with a calculation: 58 nights x 1.5 hours awake, plus half of the next day lost = 58 x 5.5 = 319 hours in a quarter. Two weeks with three people: 240.

## 4. More people

Four is too few. Together with the neighboring team: eight. They do not know the services. So: one page for each alarm (now 7 instead of 23), each one tried by somebody of the **other** team. 4 of 7 failed at the first time:

- Twice: a right was missing
- Once: the link led to a dashboard that had been deleted
- Once: "switch over the database". How?

## 5. A game

Friday, 14:00, 45 minutes. A colleague plays the fault in the test system. Nobody leads for 11 minutes. In the review they laugh, but they write down: **who is called first, leads, until they hand it over.**

Two weeks later again: 40 seconds.

## 6. After a quarter

| | Before | After |
|---|---|---|
| Alarms in 13 weeks | 143 | 15 |
| At night | 58 | 4 |
| Real ones | 26 | 13 |
| Time until somebody answers, half of the cases | 9 min | 2 min |
| Time until it is smaller, half of the cases | 51 min | 17 min |
| People | 4 | 8 |

15 alarms in 13 weeks: about one a week. The real cases were halved too, because the leak had been the cause of some.

Jonas is still there. He now leads the monthly look at the numbers.

## 7. The review that helped the most

A release had switched off orders for 23 minutes. The first draft said: "Mia forgot the setting."

Asked again: how could she know? The setting stood in a document that is opened for each release, point 31 of 44. Three others had forgotten it too, with luck.

Task: the program does not start without this setting, and the release goes back by itself. The list with 44 points has 9 now.

## What to notice

- Nobody had counted for two years.
- The restart had hidden the leak, each time.
- People who do not know the service tested the pages. That is who stands there at night.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

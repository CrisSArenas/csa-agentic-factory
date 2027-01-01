# Example: 96 became 2,100

*Made up. Prices are made up. The arithmetic is real.*

## 1. The mail

A small team, a directory for hiking trails. 14,000 pages, 40,000 visitors a month. The bill was always 96. On the 9th of the month, a mail: "You have reached 2,000% of your budget."

"But we had set a limit!" They had set a **budget**. It sends a mail. The stop beside it was off.

## 2. What is expensive?

| Line | Normal month | Until the 9th |
|---|---|---|
| Function calls | 0.3 million | 41 million |
| Processor time | small | 1,240 |
| Traffic out | 200 GB | 3.9 TB, 780 |
| Base | 80 | 80 |

1,240 + 780 + 80 = 2,100.

## 3. Who comes?

Logs, one hour, by `user-agent`:

| | Calls |
|---|---|
| Three robots for AI training | 148,000 |
| One without a name, from one data center | 71,000 |
| Google, Bing | 2,100 |
| People | 190 |

People: 190 of 221,290. Less than one in a thousand.

What do they ask for? `/trails?region=...&length=...&sort=...&page=...`. The filter page. 40 regions x 8 lengths x 5 kinds of sorting x 30 pages = 48,000 addresses, with further filters several million. The robots follow **each link**.

## 4. Why is each visit a function?

The page read the address in a way that made the **complete** route "for each visit". Also the 14,000 trail pages, because the common frame showed "Hello, Anna" at the top. One line, for 300 people with a login.

## 5. Today, one hour

| Step | Effect |
|---|---|
| Rule at the entrance: the robot without a name is refused, the three others too | -99% |
| The stop is switched on, at 400 | Peace |
| `robots.txt`: filters not allowed | For the polite ones |

Discussed: shall the AI robots see the trail pages? The team wants to be found by assistants. So: yes for `/trail/...`, no for `/trails?...`. That is a decision of the owner, and not of technology.

## 6. This week

- Trail pages static, renewed when somebody changes one. The name at the top comes afterwards, from the browser
- Filter page: the normal 40 regions static. The rest is filtered in the browser: 14,000 trails in short form are 380 KB compressed, loaded once
- Pictures into a storage without a price for traffic

| | Before | After |
|---|---|---|
| Functions for a visit of a trail | 3 | 0 |
| Time to first byte, from Australia | 1,900 ms | 60 ms |
| Function calls a month | 0.3 million, without robots | 9,000 |
| Bill | 96 | 80 |

The quicker page was not the goal. It came for free.

## 7. The 2,100

The support was asked, with the log and the repair: 1,500 back, once. A friendly mail with facts was worth it.

## 8. What stays

1. Stop is on, and it was tried: limit set to 1 in a test project. It was off after some minutes
2. An alarm by **speed**: more than three times of yesterday
3. In the build: a list of routes with their kind. If one changes from static to "for each visit", the pull request is red
4. Each month a look: who visits us?

## What to notice

- A budget is not a limit. Read what it does when it is reached.
- One greeting at the top had made 14,000 pages expensive.
- Blocking helped in an hour. Making it static repaired it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

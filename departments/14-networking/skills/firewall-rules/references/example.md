# Example: 312 rules, and an audit in ten weeks

*Made up. The arithmetic is real. Public addresses are from ranges for documents.*

## 1. The start

An old firewall, 9 years, 312 rules. The auditor will ask for the owner of each rule. The plan of a colleague: "Ask all departments which rules they need." That was tried two years ago. After three months, there were 11 answers.

So we ask the **log**, and not the people.

## 2. What the script finds

```
$ python scripts/rules_check.py rules.csv
```

| Finding | Rules |
|---|---|
| Administration open to the internet | 2 |
| Any to any | 1 (number 207) |
| Never reached, because an earlier one covers it | 74 |
| No hits since the counters started (400 days) | 96 |
| No owner | 261 |

74 rules lie behind number 207, or behind other wide ones. They can never fit. They **look** like protection.

## 3. Day 1: the two dangerous ones

| Rule | Opens | Found |
|---|---|---|
| 31 | Remote desktop from everywhere to 203.0.113.20 | For an external company, "only for the migration", 2021 |
| 88 | SSH from everywhere to 203.0.113.44 | 3,100 wrong logins each day in the log |

Rule 31 was closed the same day, with a yes from the owner: no successful login in 400 days. Rule 88 had a real user: one partner, from **one** address. The rule is now exact.

## 4. Number 207: any to any

It has 61% of all hits. Deleting it stops the company. So the way in steps:

Logging for 30 days. 48 million lines. Grouped by source zone, target and service:

| | Flows | Share of the lines |
|---|---|---|
| The ten largest | 10 | 97.1% |
| The next | 23 | 2.6% |
| The rest | 118 | 0.3% |

118 flows sound like much work. Looked at closely: 90 were printers and laptops that search for something which does not exist anymore. 19 were a scanner of the security team. 9 were real.

So 10 + 23 + 9 = **42 exact rules** replaced "everything".

## 5. The day of the change

Week 6, Tuesday 18:00. Number 207 changes from "allow" to "deny, with log". Not deleted: if something stops, one click brings it back, and the log shows the exact line.

| When | What |
|---|---|
| Tuesday, 18:20 | The backup of one server fails. In the log: a new server since last week. Rule added |
| Wednesday, 8:05 | The coffee machine on floor 3 cannot order coffee. Real, and funny. It is now in the zone for devices |
| 1st of the month | The accounting export to the bank. It runs only on this day. It had not been in the 30 days |

The last one is the reason why it stays for 30 days, and why the change was not made on the 30th.

## 6. The unused ones

The 74 rules that can never be reached are part of these 96, because they can have no hits. All 96 were switched off, and not deleted, with the date in the comment. In 90 days, **two** were needed again: the line for the elevator emergency call (tested once a year), and the way to the second data center.

These two now have a comment that protects them: "Used only in an emergency. Tested each May."

## 7. The audit

| | Before | After |
|---|---|---|
| Rules | 312 | 257 |
| Any to any | 1 | 0 |
| Open administration | 2 | 0 |
| With owner and date | 51 | 257 |
| Time to answer "why is this open?" | days | one look |

The count: 312 - 1 (rule 31) - 1 (number 207) - 94 (unused) + 42 (exact ones) - 1 (a doubled one) = 257. Fewer would be nicer. But each of them now has a reason.

And for the future: the rules are in git. The build refuses a rule without an owner or with any in source **and** target. Requests without the seven fields come back with a friendly question.

## What to notice

- The log answered in 30 days what people had not answered in two years.
- 74 rules did nothing, and everybody had believed in them.
- "No hits" does not mean "not needed". Two of 96 would have been dangerous to lose.
- Deny with log, and then wait for the end of the month.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

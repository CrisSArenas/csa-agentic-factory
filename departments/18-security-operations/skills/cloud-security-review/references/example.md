# Example: 1,184 points, and one test page

*Made up. The arithmetic is real.*

## 1. The order

A platform for schools, AWS, 4 accounts. A large customer wants a proof. Reading role for three days, yes in writing for reading settings. Not for contents.

What may never leak? Marks and notes about pupils. 310,000 children.

## 2. The tool

Prowler: 1,184 finds, 97 "critical" or "high". By cause:

| | Finds |
|---|---|
| Logs of storage, versions, encryption with own keys | 611 |
| Labels, names, old versions of functions | 318 |
| Security groups, wide | 158 |
| Identities | 74 |
| Public | 23 |

318 + 611 + 158 + 74 + 23 = 1,184.

## 3. The accounts

4 accounts are known. On the bill: 5. The fifth, "hackathon-2023". Nobody has thought of it. It was not in the report of the tool either, because nobody had given access.

## 4. Looking for ways

From outside, the 23 public things. 19 are the website. 3 are downloads, on purpose. 1: a function with an address, without login, in the **fifth** account. A test page: "Ask the school bot".

What may its role do?

```
hackathon-bot-role:  sts:AssumeRole on arn:aws:iam::<production>:role/data-reader
```

And `data-reader` in production trusts the **complete** fifth account. Somebody had wanted to show real data at the hackathon. For a weekend, in 2023.

```
Internet -> test page (no login) -> role -> data-reader in production -> table with marks, all schools
3 steps
```

Needs: a hole in the test page that lets one run code or see the login data of the function. Is there one? We did **not** try it, that was not allowed. The package list says: a library from 2023, with a known hole of exactly this kind, in the list of used ones.

At 11:20 we call the lead. Not in the report of Friday.

## 5. The same day

| Time | |
|---|---|
| 11:25 | Trust in `data-reader` taken away. Yes from the owner by telephone. One line |
| 11:40 | Did somebody use it? Logs of production: this role was taken from the fifth account on 3 days in 2023. Since then never |
| 12:10 | Test page off, account gets an owner, will be closed on Friday |
| 14:00 | Who else trusts foreign accounts? 11 roles. 2 more without a reason |

Logs go back to 2022: lucky, and a good rule from somebody at that time. So one can say "was not used", and not only "probably".

## 6. Top of the report

| # | Somebody can ... | Cut |
|---|---|---|
| 1 | from the internet, in three steps, reach all marks | **Repaired on the same day** |
| 2 | with a pull request in the public repository start the pipeline with a role that may do everything | Condition, two roles |
| 3 | as each of 14 developers, read all secrets of production | Rights by the hour |
| 4 | delete data **and** backups with one account | Backup in an own account, lock |
| 5 | do all that without an alarm | 6 rules |

Five changes at the top, 9 days of work. They cut all ways that we had drawn.

And the 611? One setting as a default in Terraform, and a rule: 480 of them disappear in the next weeks by themselves. Are they important? A little.

## 7. The customer

Got: one page, the method, the five points with the state "repaired" or a date, and what was not looked at (the program itself, the laptops, the schools' side). He asked only about number 1. The answer "found by us, repaired in 15 minutes, never used, here is how we know it" has helped more than each certificate.

Eight weeks later, the same ways again: 0 of 5.

## What to notice

- The most dangerous thing lay in the account that nobody had named.
- No single point was red in the tool. The **way** was.
- It was not tried out, and still proven enough to act.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

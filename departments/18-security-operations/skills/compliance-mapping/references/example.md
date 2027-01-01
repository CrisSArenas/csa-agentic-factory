# Example: three frameworks, 31 measures

*Made up. The arithmetic is real.*

## 1. The start

A software company with 85 people, product for hospitals. In one week come: a customer in the USA (SOC 2), one in Spain (ISO 27001), and a letter of the lawyer (NIS2 probably applies, as a supplier and by size: to be checked). Proposal of a consultant: three projects, three people, 240,000.

## 2. What do they demand?

Put side by side: ISO annex 93 possible measures, SOC 2 (security) 33 criteria, NIS2 ten fields. 136 lines.

Sorted by what one must **do**: 31 measures. 88 of 136 lines hang on only 12 of them: login, rights, leaving, changes, updates, backup, logs, incidents, suppliers, training, risks, list of systems.

## 3. Gaps, by showing

Not "do you have a process for leaving?" ("Yes, of course"). But: "Show me the last five who left."

| | Exists | Lived | Shown |
|---|---|---|---|
| Of 31 measures | 24 | 15 | 6 |

The five who left: 3 closed on the same day, one after 11 days, one **still active** after 7 months. His account could read the code. Closed at once, log looked at: no login. 15 of 31 is the honest number.

## 4. Order

By danger, and not by the number in the standard:

| Month | |
|---|---|
| 1 | Leaving, strong login, no keys without an owner |
| 2 | Backup in another account, **restored**: 9 hours, promised were 4. In the risk list with a date |
| 3 | Updates with deadlines. Alarms: a service looks at night |
| 4 | Suppliers: 61. Important: 9. Two had no contract for data |
| 5 | Incident played with management: nobody knew who reports to the authority. Now there is a page |
| 6 | Policies: nine, one page each. Written by those who do it |

## 5. Evidence

| Measure | Query, on the 1st of each month | Time |
|---|---|---|
| Changes with two people | Git platform: merged without a review | 0 min, by itself |
| Leaving | Personnel list against accounts | 0 min |
| Rights | List to each boss, answer by click. What was taken away is in the log | 20 min each, by quarter |
| Backup | Record of the restore | Comes from the test |

First month: 14 changes without a review. All of them by one robot, and two by the head of development, "only a typing error". The rule now counts for everybody. He has told it himself, in the team meeting.

## 6. The audits

| | |
|---|---|
| ISO, month 9 | Two small deviations: training of two new ones missing, list of suppliers without one. Certificate |
| SOC 2 type 2, months 7 to 12 | One exception: in October the review of rights was 9 days late |
| NIS2 | Lawyer: applies. Registered. The measures were there. New: training **for management**, and the way for 24 hours |

Auditor of SOC 2: 25 samples. 24 found within ten minutes.

## 7. Cost

| | |
|---|---|
| One person, 70% for a year, tools, two audits | 128,000 |
| Instead of | 240,000, and three lists |
| Second year | 46,000 |

And a questionnaire with 280 questions: before 5 days, now 3 hours. 241 answers from the library, 39 by a person.

## 8. What nobody had planned

In month 11, a laptop was stolen, with access to the test system. Closed after 25 minutes. Who does what was clear, because it had been played. "For this, we have done it," said the boss. Not for the certificate.

## What to notice

- 136 demands became 31 measures.
- "Exists" 24, "lived" 15, "shown" 6. Only the middle number is security.
- The account of 7 months was found by one question: "show me".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

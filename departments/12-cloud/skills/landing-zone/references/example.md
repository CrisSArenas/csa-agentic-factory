# Example: one account, 340 things, 25 people

*Made up. The arithmetic is real.*

## 1. The start

A company with 25 developers has one AWS account since 2019. Production, test, trials, everything. 340 machines, databases and buckets. The bill: 41,000 each month. And then a student starts a machine for a trial in the same network as the database with customers, with a password that was `test1234`.

Nothing happened. But everybody asked the same question: what if?

## 2. Looking, two days

| | Number |
|---|---|
| Users with administrator rights | 19 |
| Keys older than one year | 31, and 12 of them without any use |
| Resources without a label | 212 of 340 |
| Nobody knows what it is | 58 |
| Regions in which something runs | 5. Planned was 1 |

In the four other regions: 3 forgotten machines, 410 each month.

## 3. Small, on purpose

The first idea: Control Tower, a network center, 14 accounts. We made a list of what the company **really** needs in the next year:

| Account | For |
|---|---|
| management | Only organization and bill |
| log-archive | Logs |
| security | Alarms, reading everything |
| shared | Images, pipelines, names |
| shop-prod, shop-test | |
| data-prod, data-test | |
| sandbox | |

Nine. No center: there is no data center, and the two applications speak through an API. Saved: about 900 each month, and a month of work.

Control Tower yes, because it brings logs, login and the first rules in a day. The rest in Terraform.

## 4. The rules, first as a report

Seven hard rules. Two weeks only watching (in a copy of the folder, with the same rules for the test accounts):

| Rule | Would have hit | What was behind it |
|---|---|---|
| Only one region | 44 calls | 41 by certificates for the CDN, which must be in another region. Exception |
| No public storage | 2 | One was the website. It went behind the CDN |
| No users with keys | 6 | 4 pipelines now with OIDC. 2 old programs got an exception until summer |

Without these two weeks, the website would have been down on the first day.

## 5. The move

The old account became "old", and came into the organization first, in a folder without rules. Then, in this order:

1. Test environments: built new from code. 3 weeks, because much was missing in the code
2. The 58 unknown ones: a label "will be stopped on the 15th". On the 15th stopped, and not deleted. 4 people called. 30 days later, 54 deleted
3. The shop: copy of the database with replication, switched over on a Sunday, 11 minutes
4. Data: two weeks later
5. The old account is empty: closed after five months

## 6. After

| | Before | After |
|---|---|---|
| Permanent administrators in production | 19 | 0. For two hours, with a reason |
| Keys older than 90 days | 31 | 2, with an end date |
| A new account | not possible | 35 minutes |
| Bill | 41,000 | 29,800 |
| What can a stolen key of a test account reach? | Everything | The test account |

Where did 11,200 come from? 54 unknown things: 6,300. Test environments off at night: 3,100. Four regions: 410. The rest, 1,390: smaller databases in test.

6,300 + 3,100 + 410 + 1,390 = 11,200.

## 7. The attempt

As "attacker", with a key of the test account, one day: no way into production. Logs could not be deleted. After 6 minutes, the alarm came, because a key was used from an unknown country.

One thing worked that should not: from the test account, the images in `shared` could be **overwritten**. That would have been the way into production. Now only the pipeline may write there.

## What to notice

- Nine accounts, and not fourteen. Each one had an answer to "what for?"
- Two weeks of watching saved the website.
- The attempt at the end found the one thing that was not in any list.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

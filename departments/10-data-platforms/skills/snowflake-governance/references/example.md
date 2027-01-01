# Example: "our emails are masked"

*The company, users and numbers are made up.*

## The request

> "The auditor comes in three weeks. Please confirm that customer data is masked and that only admins have admin rights. And switch on the network policy for the office tonight."

Three sentences, and each one contains a guess. We change nothing today.

## 1. Look

With a role that has `SECURITY_VIEWER`, `GOVERNANCE_VIEWER` and `USAGE_VIEWER`.

| Script | Result |
|---|---|
| `1_admins.sql` | 9 people can become `ACCOUNTADMIN`: 3 directly, 6 through the role `BI_DEV` |
| `2_logins.sql` | 212 people with single sign-on, 4 with password only, 2 services with a password (`legacy_service`) |
| `3_credentials.sql` | 11 tokens: 7 in use, 4 never used. 1 key pair from 2023, shared by two programs |
| `5_tagged_columns.sql` | 14 columns tagged as personal, all 14 have a mask |
| `6_shares.sql` | 2 shares, one without an owner |

So "only admins have admin rights" is wrong: 6 of 9 got it with a job role. In May, `ACCOUNTADMIN` was granted to `BI_DEV` to install a tool.

## 2. Is it masked?

Script 5 looks perfect: 14 of 14. That is the moment to be careful, since it only knows columns that somebody **tagged**. So we search for the data, and not for the tags:

- Column names with "mail", "phone", "birth" in all databases: 5 more columns, in 3 tables
- Who builds them? Two dynamic tables and one task, all with the role `TRANSFORMER`, which sees clear values

The test, as a user with the role `ANALYST` only, and secondary roles off:

| Query | Result |
|---|---|
| `select email from cleaned.customers limit 1` | `*****` |
| `select email from published.customer_daily limit 1` | a real address |

**The claim was true for the source, and false for what people read.** 38 people have the role `ANALYST`.

## 3. The network policy

The wish was: only the office addresses, for the account, tonight. We let Snowflake calculate first:

```sql
call snowflake.network_security.recommend_network_policy(lookback_days => 30);
-- then create a candidate, not active, and test it:
call snowflake.network_security.evaluate_candidate_network_policy(policy_name => 'OFFICE_ONLY');
```

| Traffic of 30 days | Allowed by "office only"? |
|---|---|
| Office and VPN | Yes |
| The dbt jobs in the cloud | **No** |
| The dashboard product | **No** |
| The load from the shop | **No** |
| One person at home without VPN | No, as wanted |

Tonight this policy would have stopped three services, and the reports of tomorrow morning. **So this idea is given up.** Instead: one small policy for each service with its own addresses, then the people, and the account last.

## 4. The plan for the owner

| # | Change | Risk | Undo | When |
|---|---|---|---|---|
| 1 | Close the 5 open columns: mask directly on the 3 tables | A report could need clear values. Checked: none uses them | Remove the policy, by the policy admin only | Today |
| 2 | Take `ACCOUNTADMIN` from `BI_DEV` | The tool could need a right. The query history shows `create warehouse` only, so the role gets that | Grant it again | Today |
| 3 | Let the tag travel to views, dynamic tables and copies | More columns masked than expected | Switch off propagation | Week 1, in the test database first |
| 4 | The 2 services: key pairs, then type `service` | The job fails once | Old login stays for 2 days next to the new one | Week 1 |
| 5 | Remove the 4 unused tokens, and give each program its own key | Low | Create a new one | Week 1 |
| 6 | Network policies: services, people, account | Lockout | A second admin session, and the command is ready | Week 2 |
| 7 | The 4 people with password only | They cannot log in once | Help desk informed | Week 2 |

The owner agreed to 1 and 2 at once, and to the rest in order.

## 5. Proof after two weeks

| Test | Before | After |
|---|---|---|
| People who can become administrator | 9 | 3, each with a second factor |
| `ANALYST` reads an email in any of the 19 columns | 5 of 19 open | 0 of 19 |
| A **new** table made from `customers` in the test database | open | masked without extra work |
| Services with a password | 2 | 0 |
| Login of a service from a foreign address | accepted | refused |
| Failed runs because of the changes | | 1, a forgotten address of the backup data center |

## The report

> **Result:** personal columns are masked in all 8 tables that hold them. Administrators: 3.
> **We found:** emails were readable for 38 analysts in 3 derived tables, probably since March. We cannot say from the grants alone who read them. The access history shows 6 users, and the list is with the privacy officer.
> **Open:** the share `PARTNER_X` has no owner. It is still active, and you must decide.
> **Not checked:** exports to files, and the tool that keeps its own copy.

## What to notice

- "14 of 14" was a correct number and the wrong question.
- The tool needed one right, and had received all of them.
- A policy that is not active yet can be tested. Use that.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

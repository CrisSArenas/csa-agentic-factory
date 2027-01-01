# Example: from the first file to a proven finding

*The shop is made up. The tool output is shortened.*

## 1. The goal

The owner fears three headlines: "customer invoices on the internet", "free orders", "admin account stolen". One day, commit `4be71c0`, without the mobile app.

## 2. The plan

```
$ python scripts/audit.py plan
96 code files in 11 units. 41 files left out (see `status`)

$ python scripts/audit.py status
UNIT  RISK  FILES  STATUS        SIGNS
U-01   high  9     not reviewed  entrance, access, query       src/invoices
U-02   high  11    not reviewed  entrance, access, secret      src/login
U-03   high  7     not reviewed  entrance, money, query        src/orders
...
LEFT OUT: 28 tests, 9 generated or from others, 4 too large
```

We read the list of files that were left out. `tools/export_all.py` is there as "too large". It is a program that exports **all** customers. We review it by hand, and name it in the report.

## 3. Leads

The code scanner reports 14 places, and 2 are in `src/invoices`. Both are about a weak hash in a file name. Nothing about access. That is normal: a scanner does not know who may see which invoice.

## 4. The hunt in U-01

The reviewer reads all 9 files and makes the table of entrances:

| Address | Login | Role | Checks the object? | Line |
|---|---|---|---|---|
| `GET /invoices` | yes | any | yes, by account | `list.py:22` |
| `GET /invoices/{id}` | yes | any | yes, by account | `detail.py:18` |
| `GET /invoices/{id}/pdf` | yes | any | **empty** | `download.py:41` |
| `POST /invoices/{id}/resend` | yes | any | yes, by account | `resend.py:30` |

Three have the check, and one does not. This is the claim:

> Any logged-in customer can download the invoice of another account, because `download.py:41` loads it only by its number.

## 5. The attack on the finding

A different agent gets the claim and the code, and nothing else. It tries to save the code:

| Idea | Result |
|---|---|
| Does a filter before it check the account? | `app.py:60` checks only the login |
| Does `load_invoice` check it? | No, `store.py:77` has only the id |
| Does the database limit it? | No rules for rows, and one shared user |
| Are the ids impossible to guess? | They are running numbers |

Then it writes a test with two test accounts. Account B receives the PDF of account A. **Confirmed, high:** data of other customers, with a normal account.

## 6. One claim that did not survive

The hunter of U-03 reported: "A negative quantity makes an order free." The checker found `schema.py:14`, where the smallest quantity is 1, before the code is reached. **Rejected**, and the line is the reason. Without this step, a developer would have lost half a day.

## 7. Siblings

The cause without names: *"An object is loaded with an id from outside, and without the account."* The first search finds `download.py`, so the search works. Made wider, it finds 6 places. Four have a check later. Two are real: `GET /orders/{id}/label` and the export tool from step 2.

## 8. The report

```
$ python scripts/audit.py report
Units: 8 reviewed, 1 partly reviewed, 2 not reviewed
Findings: 3 confirmed, 1 needs proof, 5 rejected
  HIGH  F-01  Any customer can download the invoices of others  (src/invoices/download.py:41)
  HIGH  F-04  The export tool can be started without a login  (tools/export_all.py:12)
INCOMPLETE: 3 units open, 0 new files, 0 problems in the findings
exit code 1
```

> **In short:** Customers could download documents of other customers. We found this in three places with the same cause. One shared function repairs all of them.
>
> **Not reviewed:** the newsletter, the reports and a part of the search, 17 files.
>
> **Good:** passwords, sessions and payments are built with care. We tried, and found nothing there.

## 9. The repair

One function `load_for_account(id, account)`. The old function without an account was deleted, so nobody can use it by mistake. Then `prove-patch`: the test fails on the old code, passes on the new, and fails again when the repair is taken out.

## What to notice

- The bug was an **empty cell in a table**, not a dangerous line.
- The list of files that were left out contained one of the three findings.
- The best repair removed the possibility to make the mistake again.
- Exit code 1 means that a serious finding is confirmed. The line INCOMPLETE stays until all units are read, so nobody can forget the three that are open.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

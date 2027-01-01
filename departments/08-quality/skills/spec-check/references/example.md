# Example: export of working hours

*Made up, to show the way. The company, the numbers and the product are invented.*

## What was ordered

> "Team leads can download the working hours of their team as a CSV file, for a month that they choose. It should work like the old report. Large teams must not be a problem. Please ready by March, because the payroll office needs it."

The agent reports: "Export implemented, all tests pass."

## Promises

Questions to the owner first: how large is the largest team? (400 people.) What is "not a problem"? (Under 30 seconds.) What did the old report do? (It showed a file from last year.)

| # | Promise | From |
|---|---|---|
| P1 | A team lead downloads a CSV for a chosen month | spec |
| P2 | Only the own team is in it | "their team" |
| P3 | Somebody who is not a team lead cannot download it | "team leads can" |
| P4 | Same columns in the same order as the old report | "like the old report" |
| P5 | 400 people, one month, under 30 seconds | answer |
| P6 | Names with special letters appear correctly in the program of the payroll office | expected |
| P7 | A month without entries gives a file with only the heading | expected |

## Proof

| # | Result | Proof |
|---|---|---|
| P1 | met | Downloaded March as `lead-a` |
| P2 | **missing** | Changed the team number in the address from 12 to 13: got the other team |
| P3 | met | As `worker-b`: refused, nothing downloaded |
| P4 | **different** | Old: `hours` as `7.50`. New: `7:30` |
| P5 | met | 400 people with invented data: 4, 4 and 5 seconds |
| P6 | **partly** | Correct in a text editor, broken in the spreadsheet of the payroll office |
| P7 | met | February of a new team: one line |

**Extras:** a button "send as mail" which nobody ordered. It sends working hours to any address.

## Why P2 was not seen

There was a test with the name `test_only_own_team`. It created one team and checked that its people were in the file. There was no second team, so it could never fail. The name was right, and the test was empty.

## The report

```
Verdict:    do not accept          Version: 5.2.0-rc1, commit 0d9e4b7
Missing:    P2  a lead can read the hours of every team
Different:  P4  7:30 instead of 7.50. Payroll calculates with this column
Partly:     P6  letters broken in the spreadsheet program
Extra:      "send as mail", sends personal data to any address. Take out?
Met:        P1, P3, P5, P7
Not checked: two exports at the same time
```

Four of seven are met. As a number this sounds like "more than half". But with P2, personal data would have been open to all team leads, and with P4, the payroll run would have failed or, worse, calculated wrongly.

## Decisions of the owner

- P2 and P6: repair.
- P4: like the old report, as written.
- Extra: take out. "If we want this, we plan it properly."

## Second round

P2: team 13 as `lead-a` is refused, and the new test has two teams. It was seen failing once. P4 compared with last year's file: same columns and form. P6 opened by the payroll office itself. Verdict: accept. The question about two exports at the same time became a small task with a name.

## What can be learned

- "Like the old report" was half a spec. One file as a sample made it clear.
- The most important promise was hidden in the word "their".
- The extra was the second most dangerous part of the whole delivery.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

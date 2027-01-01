# Example: from the goal to the report

*Made up. The commands are those of the tool.*

## 1. Goal

A library for books, small web program. Wish: "Readers can reserve a book that is lent out."

Spec exists: one page, 8 checks. Among them: "Two readers reserve at the same moment: two places in the line, and not one." And: "Who is not logged in sees no names."

## 2. Plan

```
$ factory run goal "Readers can reserve a lent book. See docs/spec-reserve.md"
T-01  Table and rules for the line          backend-builder    src/reserve/**, migrations/**   high
T-02  Button and place in the line          frontend-builder   web/book/**          needs T-01  normal
T-03  Mail when it is your turn             backend-builder    src/mail/**          needs T-01  normal
T-04  Text in the help                      docs-writer        docs/help/**                     low
Plan is on the board. Look at it, then: factory run goal --yes
```

Looked at it, five questions:

1. Each check has a task? "Who is not logged in sees no names": **none**. Added to T-01 as a check
2. Unknown at the front? Yes, the line with two at the same time is in T-01
3. Shared files? No
4. Risk? T-01 high because of the migration. Right
5. Not undoable? Mail to readers. In the test: to a file, and not to people. Written into T-03

Owner sees four lines, and says: "Yes. But a reservation ends after 3 days." That was not in the spec! Spec changed first, then T-01.

## 3. Start

```
$ factory run goal --yes --agents 2 --minutes 60 --budget 8
```

| Minute | |
|---|---|
| 0 | T-01, T-04 begin |
| 9 | T-04 ready |
| 14 | T-01, try 1: check red. Two at the same time get the same place |
| 21 | Try 2: green. Review: good. Security review: find. The answer contains the number of readers in front **with their ids** |
| 26 | Try 3: only the number. Skeptic tries 200 at the same moment: 200 different places. Good |
| 27 | T-02, T-03 begin |
| 38 | T-03 ready. Review asks: "And if the mail cannot be sent?" It tries 3 times, then the next one in the line. That is in the spec |
| 41 | T-02 ready |
| 46 | Joined, all checks: green |
| 49 | Compared with the goal: check 7 missing: "After 3 days, it is the turn of the next." Nobody had the job that looks each hour |
| 50 | New task T-05 by itself |
| 58 | T-05 ready, joined. Compared: 8 of 8, and the added one |

## 4. Look yourself

The branch is called `factory/reserve-...`. Started it: reserved with two test people. Place 1, place 2. Clock of the test 3 days forward: mail for the second one.

And one thing that no check had: the button says "Reserve" also if the book is **there**. Nobody had written what happens then. Question to the owner: "Then 'Pick it up today'." One line of text, done by hand.

## 5. Report

```
Goal reached:  yes, on branch factory/reserve-0504. Not merged.
Built:         line for lent books, button, mail, job for 3 days, help text
Proof:         npm test: 214 passed. 9 of 9 checks of the spec. 200 at once: 200 places
Not done:      mail is only tried against the test server
You decide:    1. merge?  2. text of the mail (attached)  3. shall readers see how long it will take?
Cost:          58 minutes, 5.90 dollars, 8 tries for 5 tasks
Learned:       "after 3 days" had no owner, because it is no page and no button.
               Jobs by time go into the plan as an own task.
```

## What to notice

- Two minutes of looking at the plan found a check without a task.
- The security review found ids that each normal test had passed.
- The comparison at the end found what no task had.
- The last mistake was found by a person who clicked on it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

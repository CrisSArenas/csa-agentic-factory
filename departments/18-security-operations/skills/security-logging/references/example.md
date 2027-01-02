# Example: ten questions, four answers

*Made up. Prices are made up. The arithmetic is real.*

## 1. The trial

A company with 180 people and a program for 3,000 customers. "We log everything. 220 GB a day."

One colleague plays a story, agreed and harmless, Monday 10:00 to 10:40: logs in from a VPN abroad, adds a second factor, gives an account the role "support", looks at a customer, exports a list, makes a mailbox rule.

On Tuesday, two others get only the question: "What happened yesterday between 10 and 11 with the account p.lind?" And access to everything.

## 2. Result after three hours

| Question | Answer |
|---|---|
| Who logged in, from where? | Yes |
| New second factor? | Yes, after an hour of searching |
| Who gave rights in the login service? | Yes |
| Who gave the role in the **own program**? | No. Changed in the database, no line |
| Which customer was looked at? | No |
| Exported how many? | "An export was made." How many, of what: no |
| Mailbox rule? | No. The audit of mailboxes was never sent on |
| What ran on the laptop? | Yes, EDR |
| With whom did it talk? | DNS: no |
| Were logs changed? | Nobody knows who could |

4 of 10. With 220 GB a day.

## 3. What are the 220 GB?

| | GB a day | Question that it answers |
|---|---|---|
| Firewall, refused ones from the internet | 96 | None |
| Load balancer, each request | 61 | Some |
| Kubernetes, output of the programs, with debug | 48 | For operation, and not for safety |
| All the rest, including logins and cloud | 15 | Most |

96 GB for the information that the internet knocks at doors.

## 4. Changes, three weeks

| | GB a day | |
|---|---|---|
| Refused ones: only counted, by hour | 96 -> 0.1 | One line an hour shows a wave too |
| Load balancer into cheap storage, 12 months, fetched when needed | 61 -> 0 in the SIEM | Needed twice a year |
| Programs: into the system for operation | 48 -> 0 | They help developers, not defenders |
| Mailbox audit, all kinds of sign-ins | + 2 | What the last attack would have shown |
| DNS | + 6 | Names that only one computer asks for |
| Own audit log | + 0.3 | Who changed the SIEM itself |
| Rest | 15 | unchanged |
| **In the SIEM** | 23.4 | before: 220 |

Price: 220 x 30 x 1.10 = 7,260 a month before. Now 23.4 x 30 x 1.10 = 772, plus storage 190.

## 5. The own program

Eleven kinds of events, by the table in [own-apps](own-apps.md). Written in the same transaction. Nine days of work, most of them for finding all the places where roles are changed: **six**, and two of them were scripts of support that went directly to the database. Since then, they go over the program.

One test failed in a good way: export of a list with `=cmd|...` as a name. In the log harmless. But in the exported Excel file it would have been run. Own task, repaired on the same day.

## 6. The same trial, three months later

Another story, other people. 10 of 10, in 25 minutes. "18,240 records, list 9, for tenant 31, from the VPN address, two minutes after the new role."

And question 10: an administrator of the cluster tries to delete lines in the log account. Refused, and after 4 minutes someone called them.

## 7. Two months after that

A customer: "Someone has our list of contacts." Answer on the same day, from the audit log: no export by support, no strange login. One export, by an employee of the **customer**, one day before he left. They could show the line.

That ended the matter in one telephone call.

## What to notice

- 220 GB, and the smallest part had the answers.
- The trial took a morning, and decided about everything.
- The own program was blind. Nobody had seen that, because "we log everything".

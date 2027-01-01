# Example: a booking system for doctors

*Made up.*

## 1. Occasion

Small company, 6 people, 210 practices, 400,000 patients. Large practice asks: "How do you protect that?" Proposal inside: buy a pentest.

Order: first one hour with a board. Otherwise testers look for a week at what is easy to see.

## 2. Headlines

1. "Patient's diagnosis on the net"
2. "Practice closed for two days, no calendar"
3. "Patients get appointments cancelled by strangers"

## 3. Picture

As in [drawing](draw.md). At the question about Sunday, somebody draws: "Support connects to the database with a program. From home."

Everybody looks at the arrow. It goes past the login, the rights, the log.

## 4. Six questions, 24 answers, the first seven

| | Sentence | Protected today |
|---|---|---|
| R1 | Laptop of support stolen: direct access to all patients | Password of the laptop |
| R2 | Former employee: shared password of the admin page, since 2023 | Nothing |
| R3 | Practice A changes the number in the address, sees patients of B | "We check that." Looked: 41 of 44 addresses |
| R4 | Somebody cancels appointments by link from a mail: numbers run consecutively | Nothing |
| R5 | Criminals encrypt the server, backup lies with the **same** account | Nothing |
| R6 | Mail service gets name and "reason for the visit" | Contract. But needed? |
| R7 | Somebody locks all practices out by wrong passwords | Lock after 5 attempts. So it is possible |

R3 was the reason why nobody had been worried. "We check that" was 93% true.

## 5. Decided

| | What | Who | Until | Test |
|---|---|---|---|---|
| R5 | Backup into an account of its own, cannot be deleted for 30 days | Ben | Friday | Delete with the normal account: refused. Restore: done |
| R2 | Own accounts, second factor | Ana | Friday | Old password: refused |
| R1 | No direct access. Tool with "reason", one patient at a time, log | Ben | 4 weeks | |
| R3 | 3 addresses repaired, then rows by practice guaranteed by the database | Ana | Today / 3 weeks | Collection of tests goes over **all** addresses |
| R4 | Random link, asks for the birthday | Cai | 1 week | |
| R6 | Reason out of the mail | Cai | Today | |
| R7 | Slow down instead of locking | Cai | 2 weeks | |

Order: not by number. R5 and R2 first: harm largest, work smallest.

## 6. Accepted

"Provider of the data center fails for a whole day": practices print the list of the day at 18:00. By the managing director, until the end of the year.

## 7. The pentest?

Later, after eight weeks, with the seven as goals. Testers found 2 medium ones. And one wrote: "Seldom that somebody tells us where to look."

## 8. For the large practice

Two pages: picture (without details), headlines, what protects, what comes until when. Signed after a week.

## 9. Half a year later

New: app for patients. Same picture, one more arrow, 40 minutes. New: R8, old versions of the app.

## What to notice

- "How do you look at it on a Sunday?" drew the most important arrow.
- "We check that" was true in 41 of 44 cases.
- One hour, and the two largest risks were gone on Friday.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

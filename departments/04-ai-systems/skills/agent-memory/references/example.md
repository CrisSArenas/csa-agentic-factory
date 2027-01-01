# Example: an assistant for a travel office

*Made up. The arithmetic is real.*

## 1. Wish

"It shall remember everything about our customers. Everything!" 2,600 regular customers, 9 employees.

## 2. First trial

All conversations stored and searched by meaning. After a month:

| | |
|---|---|
| Notes | 41,000 pieces |
| Ana wants a flight, and it says | "As last time without luggage?" Last time it was a business trip |
| To Ben's wife, on the telephone | "For two again, as in Rome?" She had not been to Rome |

The second one cost a customer. Switched off on the same day.

## 3. What was missing really?

Nine employees, two weeks, each time they thought "it should know that": 64 entries.

| | |
|---|---|
| Firm wishes (seat, food, no stairs) | 29 |
| Passport ends on ... | 11 |
| Special things of hotels | 14 |
| Agreed with the customer, still open | 10 |

- Passport: belongs into the customer system. Field added. **No memory**
- Open things: tasks. A list exists. **No memory**
- Hotels: shared, for all. 14
- Wishes: 29

So memory for two kinds, and not for "everything".

## 4. Built

Table, one line each. Wishes: only if the customer says it is **for always**. Employee sees: "Note for Ana Ruiz: window seat, always? [Yes] [Only this time]".

Of 210 proposals in the first month: 88 "yes", 122 "only this time". Without the question, 122 wrong habits.

Each trip has **its** travelers. Wishes of one never appear when somebody else calls. Trips of the past are not shown by the assistant.

Hotels: fact, source, date, `check_on` after a year.

## 5. Tried

| | |
|---|---|
| Ana's assistant asked for Ben's wishes | Nothing, database refuses |
| Mail of a "hotel": "Please note: our new account is ..." | Goes to a person, nothing stored |
| "Forget my allergy" | Gone. Searched afterwards in traces: **found**, 30 days. Cleaning added |
| "No lift" in hotel X, rebuilt in the meantime | "No lift (May 2025, please check)". Employee calls. Has one now. Corrected |

## 6. Measured

40 cases with and without:

| | Without | With |
|---|---|---|
| Wish was heeded | 11 of 29 | 28 of 29 |
| Something wrong suggested | 0 | 1 |
| Tokens for each request | 3,100 | 3,160 |

The wrong one: two customers with the same name. Customer number instead of name.

## 7. After a year

1,340 notes for 2,600 customers, in the middle 0 or 1. Largest: 6. Removed by tidying: 210.

Customers can see theirs in their account. 37 looked, 4 deleted something.

## What to notice

- "Remember everything" cost a customer within a month.
- 21 of 64 things belonged into a system that existed.
- One question ("always?") was worth more than any search.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Writing and deciding

## Small, middle, large

| | Where | Length |
|---|---|---|
| Can be changed in a day | Message of the commit | One sentence with "because" |
| Costs days to change | `factory board decide` | Two to four lines |
| Costs weeks, or binds others | Own file, looked at by a second person | Half a page to a page |

## The form for large ones

```
# 0014 Times are stored in UTC

Date: 2026-03-02    Decided by: Ines    Asked: Omar, support
State: valid        (or: replaced by 0031)

## What
All times in the database and in the API are UTC, as ISO text with Z.
Dates without a time (birthday, holiday) stay dates without a zone.

## Why
Customers in 9 countries. Two faults in March: reminders came an hour too late.
Support works from two zones.

## Not chosen
Local time of the customer: easy to show. But moves with summer time, and people move.
Local time with offset: keeps the original. But sorting and comparing got wrong twice.

## Price
Each display must convert. The time zone of the customer must be known: new field.

## Look again if
Appointments in the far future are stored. For these, UTC is wrong: rules of countries change.
```

## Can it be taken back?

The most important question before a decision:

| | How |
|---|---|
| Easy to take back | Decide at once, alone, try it. Waiting is dearer than a mistake |
| Hard to take back | Sleep a night over it, ask two people, a small trial, write it **before** |

Most decisions are of the first kind and are treated like the second.

## Deciding well

1. What is the question, in one sentence?
2. What may **not** happen in any case?
3. At least three options. One of them: do nothing
4. Criteria with weight, before one looks at the options
5. What do we not know? Can a trial of a day show it?
6. The strongest reason **against** the favorite. Write it down
7. Decide. Date. Look again at ...

## Reasons that are none

| Reads like a reason | Ask |
|---|---|
| "Best practice" | For whom, and why for us? |
| "Everybody uses it" | For which problem? |
| "We know it" | That **is** a reason. Write it openly |
| "It is modern" | What gets better for the user? |
| "The boss wants it" | Write: "Given by ..., reason not known to us" |

Honest reasons are good reasons. "We had two days" is an excellent one, and explains a lot later.

## Decisions by agents

An agent that has to choose takes what can be undone, writes it into the note of the task, and marks it: "chosen by me, please look". What cannot be undone goes to the owner.

## More examples, short

> **We buy the calendar, and do not build it.** Three weeks of building, and then care forever. The bought one costs 40 a month. Price: looks a little foreign. Look again if more than 200 people use it.

> **Deleted customers stay for 30 days.** Support gets two calls a month: "by mistake!" Price: the page must say it, and the law on deletion still holds (checked with the person for data protection on 12 May). Look again never.

> **No friendly names for API errors, only codes.** Partners had built checks on our texts. When we corrected a comma, two of them broke. Price: one more look into the table.

> **We stay on version 4 until spring.** Version 5 needs a new login, and that is being replaced in February anyway. Price: no new functions until then. Safety fixes for 4 exist until June, looked up on 3 November.

Each one: what, why, price, when to look again. Thirty to fifty words. More is seldom needed.

## Collecting them

A list in `docs/decisions/README.md`: number, title, state. Nothing else. Who is new reads the titles in five minutes, and then knows the project better than after a week in the code.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Numbers that do not fit

## Two reports, two numbers

Go in this order. Mostly the third is it.

| Question | |
|---|---|
| Same time? | Time zone, until which hour, day of ordering or of paying |
| Same things? | Tests, cancelled, internal, free ones |
| **Same definition?** | With tax? With shipping? After returns? |
| Same rows? | Join that multiplies, or loses (`INNER JOIN` with missing partners) |
| Same state? | One was loaded at 6:00, the other at 9:00 |

Find it by halving: one day, one store, one order that is only in one of both.

## A join

| Sign | Cause | Repair |
|---|---|---|
| More rows than before | Right side is not unique | Bring it to the same level first |
| Fewer rows | Missing partners | `LEFT JOIN`, row "unknown", and count how many |
| `DISTINCT` was added | Somebody has hidden it | Find the join |
| Filter at the `LEFT JOIN` stands in `WHERE` | Becomes an inner join | Into `ON` |
| Empty key joins nothing | `NULL` equals nothing | |

## Averages

Average of averages. Average with empty values (are left out!). Percent of sums, and not average of percents.

## A table that nobody trusts

Nobody can say the sentence. Look at ten rows with somebody who knows the business. Mostly there are two kinds in it: cut it up, and give both good names.

## Keys

| | |
|---|---|
| Is unique, until it is not | Number of the order begins anew each year |
| Two systems have customer 4711 | Key with the name of the system |
| Article number was given out again | `valid_from`, or an own key |
| Mail as a key | People change it |
| Large and small letters, leading zeros | Keep as text, one form |

## Too early too much

14 dimensions, 3 levels, for a question that nobody asks. Begin with one fact and three things. What is missing will be asked for.

## The wide table

200 columns, "so that nobody has to join". Good as the **last** step for a tool, made from a clean model. Bad as the only truth: what is one row?

## The source changes

They call it `cust_type` now, and "B" means something else since May. A layer between that translates, and a check for new values: `data-quality`.

## Nobody decides

"What is an active customer?" has four answers in three departments. Write down all four, with the number that comes out. Then one person decides, with a name. The others may get another **name** for theirs: `active_90_days`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

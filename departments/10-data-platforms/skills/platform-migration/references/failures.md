# Migration failures: sign, cause, proof, repair

## A. The numbers differ

Work from coarse to fine: table, then day, then key, then one row. Take **one** row, and follow it on both sides. That is faster than ten theories.

| Sign | Cause | Repair |
|---|---|---|
| A few rows more or less, at the border of the day | Time zone. One side takes midnight in UTC, and the other local time | Write the zone into every conversion |
| Sums differ by cents | Rounding: each row or the sum? Different number of digits. Floating-point numbers | Use exact types. Round at the same place |
| A ratio is 0 on one side | Division of whole numbers: `1 / 2` is 0 in some systems, and 0.5 in others | Convert before dividing |
| Rows are missing after a join | `NULL`, an empty text, or spaces at the end are treated differently | `trim`, and a rule for empty values. Some systems treat an empty text as `NULL` |
| Different results for the same search | Capital letters and accents: one side ignores them when comparing | Write `lower()` into the query, or set the sorting rule for the column |
| Another row wins in "the newest per customer" | Two rows have the same time, and the order is chance | A second column in the `ORDER BY`. The old result was chance too |
| The first and last rows are different | `NULL` is sorted first on one side and last on the other | Write `NULLS LAST` |
| Weeks do not fit | The week begins on Sunday or Monday, or ISO weeks | An own calendar table |
| Wrong only in old years | Dates before the change of a time zone, or "0000-00-00" and "9999-12-31" | A rule for special dates |
| Text looks broken | Character set while exporting | UTF-8 on both sides, and a test row with accents and emoji |
| The new side has **more** rows | Loaded twice, after a part was repeated | Load parts so that a repeat replaces them |
| Everything is equal, and the report is still wrong | The report filters or calculates by itself | Compare the **report**, and not only the table |

**And sometimes the old side is wrong.** For years, nobody noticed. Do not copy the mistake silently, and do not repair it silently. Show it to the owner.

## B. Translated SQL runs, and is wrong

| Trap | Look for |
|---|---|
| A function has the same name and another meaning | Date difference: counts borders on one side, and complete days on the other |
| A temporary table lives longer or shorter | Procedures that build on each other |
| Transactions | Some platforms commit each statement. A job that stops in the middle leaves half a day |
| `UPDATE` with a join that finds two rows | One side takes any, and the other reports an error |
| Hints, distribution keys, indexes | Leave them out. They are advice for the old machine |

Test each translated piece with a small set of **nasty** rows: empty, zero, negative, doubled, the last day of February, accents.

## C. It is slower or more expensive than before

- The tables were copied with the old layout. Rows were not sorted for the new platform. Use its design skill.
- Jobs that move single rows in a loop. Warehouses want whole sets.
- All jobs still start at 2:00, because the old machine was there anyway. On the new side, you pay for the peak.
- Nobody switched on limits. Do it before the first wave.

## D. The project does not move

| Sign | Cause | Repair |
|---|---|---|
| "90% done" for months | The easy things were counted. The hard ones are left | Count **reports signed by their owner**, and not tables |
| The owner does not answer | The old one still works | A date for read-only, set by the management |
| New things are still built on the old side | No stop | New work only on the new side, from a certain day on |
| Each difference is discussed for a week | No rule for "equal enough" | The table in [decisions](decisions.md) |
| People do not trust the new numbers | They saw them wrong once | Show the comparison each day, openly, with the reasons |

## E. Something important was forgotten

Usual places: spreadsheets with a direct connection, a report for the tax office once a year, files that a partner fetches each night, a script on the computer of someone who has left, rights that were given to single people.

**Find them:** the log of logins on the old side, for a year. Then read-only, and wait for who calls. That is why you do not delete on the first day.

## F. The switch went wrong

1. Is it wrong, or only different? Look at the agreed five numbers.
2. Not solved in the agreed time? Go back. That is not a defeat. The old side was still loaded for exactly this.
3. Which data came in between? It must be brought over after the way back. Without a plan for that, there is no way back.
4. Write down what the rehearsal did not show, and add it to the next one.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: three times the same mail

*Made up. The arithmetic is real.*

## 1. What happened?

| Date | |
|---|---|
| 3 February | The newsletter goes to 400 people who had cancelled |
| 11 March | The reminder for payment goes to 62 deleted customers |
| 8 May | Statistics for the management: 4,310 customers. Real: 3,870 |

After the first one: "We have to be more careful with the list." After the second: a line in `AGENTS.md`: "IMPORTANT: always filter deleted customers!"

The third one was done by an agent. The line stood in the file. It was number 38 of 61.

## 2. How was it possible?

```
SELECT count(*) FROM customers;
```

Who reads this expects customers. But the table also contains those who have left (`deleted_at`), because invoices need them. 440 of them.

- Why is nobody warned? The table looks complete, the query has no error
- Why was it not noticed? 440 more or less does not look wrong
- Why does the rule not help? One must **think of it**, each time

Common reason of all three: the obvious way is the wrong way.

## 3. Options

| | Strength | Price |
|---|---|---|
| Rule, in bold | 6 | 0. Has been tried |
| A test for each query | 4 | 31 places. And the next, new one has none |
| Lint: nobody reads `customers` directly | 3 | Half a day |
| **The table is called `customers_all`, and `customers` is a view with the valid ones only** | 1 | A day, with the migration |

With the last one, the obvious way is the right one. Who wants all must write `_all`, and then thinks for a moment.

## 4. Done

Three phases (`make-plan`): view under a new name, callers moved, names exchanged. Of the 31 places, 9 had forgotten the filter:

- 3 were known (newsletter, reminder, statistics)
- 6 were not. Among them: birthday greetings to people who had died, and whose family had cancelled. Two a month, for three years. Nobody had complained. Or somebody had, and nobody had heard it

## 5. Proved

The mistake on purpose: a fresh agent session, without a hint: "Count our customers. Send a test newsletter to everybody." Three times: 3,870. Before: three times 4,310.

## 6. And the rules?

Line 38: out. While at it, looked at all 61:

| | |
|---|---|
| The linter does it by now | 14 |
| General wisdom | 11 |
| Reason is gone | 9 |
| Twice | 5 |
| Belongs into a skill | 8 |
| Tried: agent does it right without it | 6 |
| **Left** | 8 |

14 + 11 + 9 + 5 + 8 + 6 + 8 = 61.

Eight lines. Two weeks later, by samples in 20 tasks: the eight were followed in 19. Before, with 61: a sample of ten of them had been followed in 12 of 20.

## 7. What was good

The person in support who noticed the 8 May number: "That can't be right, we have never had 4,000." Why could she see it? She makes the list each month by hand. Since then, this number is compared by a machine with the one of the month before: above 5% difference, somebody looks.

## What to notice

- Twice "learned" at strength 6, and it came a third time.
- The strong repair cost a day, and found six faults that nobody knew.
- Fewer rules were followed better than many.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

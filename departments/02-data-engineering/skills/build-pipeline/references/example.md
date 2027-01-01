# Example: 43 stores, one file each night

*Made up. The arithmetic is real.*

## 1. The old one

A script on a server. Each night, 43 stores send a file. At 4:00, the script loads "everything in the folder" and appends it. For planning fresh goods. Complaint: "Store 12 always has too much bread on Wednesdays."

## 2. Looking, a week

| | |
|---|---|
| Files that came after 4:00 | 2 to 5 each night. Loaded on the **next** day, as sales of the next day |
| Store 12 | Its computer is switched off on Tuesdays. The file comes on Wednesday at 8:00, together with the new one |
| Sent twice | Store 31, each Sunday |
| Columns | Two stores have an older version: `amount` with tax instead of without |

So store 12 on Wednesday: two days as one. "Too much bread" is explained.

Store 31 on Sundays: double. Nobody had complained. There, they always had plenty of cake.

## 3. Promise

```
Sales of yesterday for each store, until 5:30, for planning fresh goods.
Complete: at least 40 of 43 stores. Missing ones are NAMED, and planned with the same weekday of last week.
Repairs: data team, telephone from 5:00. Compared with: daily closing of the cash registers.
```

"At least 40, and named" is the line that nobody had had.

## 4. Built

1. File arrives -> stored raw, with store, arrival, checksum. Same checksum again: noted, not loaded
2. Head compared. Older version: recognized, tax calculated out, **own** rule with a test
3. Day of the sale comes from the **lines**, and not from the night of arrival
4. Clean table. Refused lines into `rejected`, with the reason
5. Each run calculates the last 7 days anew, replaces them by piece
6. Checks -> exchange

```sql
-- stores that are missing for a day
SELECT s.store_id FROM stores s
LEFT JOIN daily_sales d ON d.store_id = s.store_id AND d.sale_date = :run_date
WHERE s.is_open AND d.store_id IS NULL;
```

## 5. Breaking on purpose

| | |
|---|---|
| Killed in step 5 | Table as before. Again: good |
| Run three times | Equal, checksum over the table |
| Empty file of store 8 | Store 8 is "missing", mail to the store at 5:00 |
| File of last Tuesday again | Recognized |
| A new column `loyalty_id` | Stops? No: unknown columns are noted, known ones must be there. Message in the morning |
| Line with -3 breads | That is a return! Not refused. Asked the business |

The last one: 0.8% of lines. In the first version they would have been thrown away as "impossible".

## 6. Compared with the cash registers

First day: 42 of 43 equal to the cent. One, store 22: 118.40 less. Looked at: 11 lines in `rejected`: article number with letters, `"12B"`. New kind of article since April. Rule adapted, 7 days by themselves anew, equal.

## 7. After a month

| | Before | After |
|---|---|---|
| Ready at | 4:20, with holes that nobody saw | 5:10, holes named |
| Sum equals cash registers | On 9 of 30 days | On 30 |
| Thrown away in store 12 on Wednesdays | 31 breads | 9 |
| Repeats by hand | 2 a week, each one dangerous | Somebody presses "again". Nothing happens |

And store 12: the computer stays on now. That cost a telephone call.

## What to notice

- The sign (bread) led to the time zone of the truth: day of arrival or day of sale.
- "Missing ones are named" was worth more than being complete.
- The refused lines were twice right, and the rule was wrong.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

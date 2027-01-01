# Example: success fell from 88 to 71%

*Made up. The arithmetic is real.*

## 1. Alarm

Tuesday, 11:20. "late_parcel: 50 runs, success 70%. Usual 88%." No release since Friday.

## 2. Since when, for whom?

| | Before 9:40 | After |
|---|---|---|
| Runs | 118 | 97 |
| Success | 88% | 69% = 67 |
| Steps, middle | 4 | 4 |
| Steps, 95 of 100 | 9 | 15 (the limit) |

The middle is equal: so most are fine, and **some** go to the limit. Which ones?

By carrier: A, B, D, E as always. C: 4 of 29.

Without C: 63 of 68 = 93%. So the others are even fine.

## 3. One run

```
r_2207  ended limit_steps  0.11  38 s
 1 model
 2   find_order 88012             ok   1 parcel, carrier C, no CX0044...
 3 model
 4   carrier_status CX0044...     ok   "state: unknown. events: 0"
 5 model
 6   carrier_status CX0044...     ok   "state: unknown. events: 0"     repeat_of 4
 7 model
 8   warehouse_events 88012       ok   handed to carrier C on 2 May
 9 model
10   carrier_status CX 0044...    ERROR wrong form
...
15 limit
```

At step 4, a good colleague would have called C. The agent cannot, and the tool says "ok".

## 4. Cause

Asked C's interface by hand:

```
200 OK   {"trackingResults": [], "notice": "Service v1 ended on 4 May 09:30. Use v2."}
```

200, empty list, and a notice that nobody read. Our tool made "unknown" of it.

## 5. First smaller, then right

11:45: `carrier_status` for C answers: "Carrier C gives no data today. Do not try again. Tell the customer that we ask and answer until tomorrow, and hand over." Ended with `handed_over` after 3 steps, instead of limit. Costs back to normal.

16:10: moved to v2. Repeated 20 of the runs: 18 good.

## 6. What had to be told

25 customers of C since 9:40. In 21 cases: limit, a person took over. In 4 cases "success"? Read: the agent had written "Your parcel was handed to the carrier on 2 May", without a date of arrival. True and useless. Written to again.

So our check lets that through. Case added, check wants: a date, or the sentence "we ask".

## 7. So that it does not happen again

| | |
|---|---|
| Tool: notice in the answer, or empty for a parcel younger than 30 days | Is an error, goes into the log |
| Alarm by **carrier**, and not only together | Would have rung at 9:55 instead of 11:20 |
| Same call twice with the same result | Loop says: "Same as in step 4. Something else, or hand over" |
| Mails of C about v2 | Went to somebody who left in 2024. Address changed |

## 8. Count

100 minutes until the alarm, 25 minutes to make it smaller, 4.5 hours to the end. Reading the run: 3 minutes.

The third line of the table, over all agents: 2.1% fewer steps.

## What to notice

- Middle equal, 95 of 100 at the limit: a **group** is broken.
- "ok" with an empty list was the real fault.
- Reading the "good" ones found the hole in the check.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

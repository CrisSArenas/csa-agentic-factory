# Example: 99 days, one hour wrong

*Made up. The arithmetic is real.*

## 1. The find

Chain of cafes with 61 shops. Somebody plans staff by "sales by hour", and notices: "In the four shops on the Canary Islands, breakfast is always at nine. I am there at eight, and it is full."

Cause: since a change on 3 February, the time of these four is stored as if they were in Madrid. One hour wrong. Found on 12 May.

## 2. Range

3 February to 12 May. 12 May belongs to the daily run, with the repaired code. So until 11 May: February from the 3rd: 26 days, March 31, April 30, May 11. **98 days.**

Counted: 4 shops, 98 days, 412,880 rows.

Title says 99? That was the first guess: 12 May counted too. Exactly this day would have been written by two jobs.

## 3. Who needs it?

Staff planning: last 8 weeks. Report "best hours": year. All four shops, all days. Small enough: everything.

## 4. What wakes up?

| | |
|---|---|
| Loyalty points | Job looks at `updated_at`. Would have given points **again** for 412,880 sales |
| Cash register closing | Takes the day of business, and not the hour. Not touched? Look at step 5 |
| Forecast for staff | Learns at night. Tell them: good |

Points: `updated_at` stays as it is, set on purpose in the job. Tried in the copy: points job finds 0 new ones.

## 5. Expected, written before

- Number of rows equal. Sum over everything equal
- Each hour moves by one to earlier
- **Day changes only for sales between 0:00 and 1:00** of the wrong time. Count: 1,904. One of the shops is at the harbor and is open until late

So closing **is** touched: 1,904 sales belong to the day before. Asked accounting: "The closings of February to April are signed. Leave day of business as it is." So only the hour and the time change, `business_date` stays. Written down as a decision, with a name.

## 6. Trial

One shop, 10 May: 1,093 rows. Ten compared with paper slips from the shop. Nine fit. The tenth: 7:58 on the slip, 7:59 in the table. Register prints at the beginning, and sends at the end. Fine.

4 seconds for one shop and day. 4 x 98 = 392 pieces x 4 s = 26 minutes.

## 7. Run

At 23:00. Portions: shop and day. After 50 pieces stopped **on purpose**, continued: piece 51. Good.

One piece "failed": shop 3, 29 March: 23 hours, and sums by hour move strangely. Clock change. In both places at the same moment, so the difference stays one hour. Checked by hand, explained, continued.

## 8. Compared

| | Expected | Seen |
|---|---|---|
| Rows | 412,880 | 412,880 |
| Sum | equal | equal to the cent |
| Other 57 shops | 0 changes | 0 |
| Sales whose day would differ | 1,904 | 1,904, marked |
| Points given | 0 | 0 |

## 9. Told

Mail as in [compare](compare.md). Answer of a shop leader: "Finally. I had planned two people for nine o'clock for three months."

## What to notice

- Points job by `updated_at`: 412,880 sales twice. Found by asking who listens.
- The expectation was written before. So 1,904 was a confirmation, and not a riddle.
- The technically right day was **not** changed, because it was signed.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

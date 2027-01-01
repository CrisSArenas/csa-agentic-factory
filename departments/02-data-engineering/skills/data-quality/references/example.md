# Example: one zero too few

*Made up. The arithmetic is real.*

## 1. What happened

A wholesaler for building materials. On Tuesday, the price of cement is 0.79 instead of 7.90 in the shop. For nine hours. 312 orders, 4,180 bags. 4,180 x 7.11 = **29,720** lost. A customer had told a friend.

"We have checks!" 126 of them. All green. Price is not empty: green. Price above 0: green.

## 2. What would hurt most?

Asked purchasing, sales, the head:

1. Wrong prices in the shop
2. Stock shows something that is not there
3. Invoices with the wrong tax

Nobody named one of the 126.

## 3. What is normal for prices?

Looked at 24 months: 61,000 changes of prices.

| Change | Share |
|---|---|
| below 5% | 88.0% |
| 5 to 20% | 11.1% |
| 20 to 50% | 0.8% |
| more than 50% | 0.1% = 61 |

Of these 61, looked at by hand: 38 typing errors, 23 real (sell-off). So 1.6 typing errors a month, for two years. Most were found by customers.

## 4. The check

```sql
SELECT n.article_id, o.price_cents AS before_, n.price_cents AS now_
FROM staged_prices n JOIN prices o USING (article_id)
WHERE n.price_cents < 0.5 * o.price_cents OR n.price_cents > 2.0 * o.price_cents;
```

And below the cost of purchase: always.

**Stop or warn?** Stop, but only **this article**. The old price stays. The other 400 of the day go through. That was the discussion: "We cannot stop the whole list because of one sell-off."

Who? The buyer who has typed it gets a message: "Cement 25 kg: 7.90 -> 0.79 (-90%). Right? [Yes, publish] [No, correct]". **They** know it, and the data team does not.

## 5. Broken on purpose

| | |
|---|---|
| Factor 10 down, up | Red |
| Two articles exchanged, 8.00 and 9.00 | **Green.** -11% and +12% |
| Cents and euros mixed for the whole list | Red for 400. Therefore also: more than 20 held = stop everything |
| New article, no old price | Green! Nothing to compare |

For new ones: against the cost of purchase, factor 1.05 to 4. Exchanged ones: not solved, written down as such. Too rare.

## 6. And the 126?

Looked at half a year of results:

| | |
|---|---|
| Never red | 97 |
| Red, nobody did anything | 21, together 340 times |
| Red and helped | 8 |

Kept: 8, and 11 of the silent ones (keys, sums). New: 5. Together 24. Deleted: 107.

126 - 8 - 11 = 107. Yes.

## 7. After half a year

| | |
|---|---|
| Held prices | 21 |
| of them typing errors | 12 |
| Longest time until corrected | 40 minutes, **before** it was in the shop |
| Alerts a week | 2, before 14 |

And one more: in October, 380 prices held at once. A supplier had sent prices without tax. Stopped, called, new file, 50 minutes.

## What to notice

- 126 green checks, and none asked "compared with yesterday?".
- Who can decide gets the message, with two buttons.
- Deleting 107 checks was part of getting better.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

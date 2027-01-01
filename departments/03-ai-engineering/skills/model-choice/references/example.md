# Example: reading 30,000 invoices a month

*Made up, also the prices. The arithmetic is real.*

## 1. Task

Wholesaler, invoices as PDF, from 1,400 suppliers. Wanted: number, date, supplier, sum, tax, lines. Today: six people type.

Proposal: "We take the strongest model of provider A."

## 2. Does it need a model?

Looked at 200: 38% come as an electronic invoice (XML). **No model**: read it. Remaining: 30,000 x 62% = 18,600.

## 3. Hard rules

| | |
|---|---|
| Data | Prices of suppliers: contract without training, region EU |
| Kinds | Scans, 5 languages, up to 40 pages |
| Time | Nobody waits. Until the next morning |

One of four candidates is out (region).

## 4. Limit

Before: what does a mistake cost? Wrong sum is found in comparison with the order (4 minutes). So: "All main fields right in 92%. And it must **know** when it is unsure."

Check by code: lines + tax = sum? Supplier known? Number not yet there? This check is worth more than each model.

## 5. Three candidates, 300 invoices

| | Strong | Middle | Small |
|---|---|---|---|
| All fields right | 96.0% | 94.3% | 85.7% |
| Of the wrong ones, found by code | 9 of 12 | 13 of 17 | 36 of 43 |
| Wrong and **not** noticed | 3 = 1.0% | 4 = 1.3% | 7 = 2.3% |
| Price for an invoice (batch) | 0.031 | 0.009 | 0.0011 |

Strong and middle: difference 5 of 300. Luck is possible.

## 6. Price for a month, 18,600

Correction: 4 minutes at 30 an hour = 2.00. Not noticed: on average 9.00 (reminder, call).

| | Strong | Middle | Small |
|---|---|---|---|
| Calls | 577 | 167 | 20 |
| Corrections (3.0%, 4.3%, 12.0%) | 1,116 | 1,612 | 4,464 |
| Not noticed (1.0%, 1.3%, 2.3%) | 1,674 | 2,232 | 3,906 |
| Together | **3,367** | 4,011 | 8,390 |

The price of the calls is nearly meaningless. Mistakes decide.

## 7. Small first, then strong?

Small one reads, code checks. Fits: done. Otherwise the strong one: 12% of 18,600 = 2,232.

Calls: 20 + 69 = 89. Corrections: of these, strong gets about three quarters right, rest 3%: 1,116. Not noticed: remains that of the small one, 3,906. Together 5,111. **Worse** than strong alone. Because the unnoticed ones of the small one come through.

Without calculating, everybody would have bet on this form.

## 8. Decision

Strong. 577 a month. And: two weeks later, a second check in code (sum against the order, before booking): unnoticed falls to 0.3%. Calculated anew: then middle costs 167 + 1,996 + 502 = 2,665 and strong 577 + 1,376 + 502 = 2,455. The distance shrinks from 644 to 210.

Stays strong. "Look again if: new version, or price falls."

## 9. After

Six people -> two, who look at the unsure ones. The others: negotiations with suppliers. And 40 more suppliers were asked to send XML: 38% -> 51%. Each one of them costs nothing at all.

## What to notice

- More than a third needed no model.
- The small one is 28 times cheaper per call, and 2.5 times more expensive in the end.
- The better check in code made the choice of the model nearly unimportant.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

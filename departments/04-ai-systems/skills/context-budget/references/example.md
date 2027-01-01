# Example: moving 140 files

*Made up. The arithmetic is real.*

## 1. What happened

Order: "Move all 140 components to the new date function." One session. The first 30: perfect. From 50 on, it forgot the special rule for empty dates. At 70 it used the **old** function in new places. At 83 stopped. Price: 61.00.

## 2. Measured

| At file | Window | Rule kept |
|---|---|---|
| 1 | 24k | Yes |
| 30 | 219k | Yes |
| 50 | 349k | 7 of 10 |
| 70 | 479k | 4 of 10 |

Before the first word: 24k. Of it: 11k rules, 9k tools (of 3 servers, two never used here), 4k descriptions of 52 skills.

Each file adds 6.5k: complete file read (4k), written anew (2k), test output (0.5k).

And the rule for empty dates: one line, in the middle of 11k.

## 3. Changed

**Fixed part**

| | Before | After |
|---|---|---|
| Rules | 11k | 2.8k. Rest into 6 files with index |
| Tools | 9k | 1.5k |
| Skills | 4k | 0.9k: 11 of 52 |
| Together | 24k | 5.2k |

**Work**: 14 portions of 10. Each a new window with a brief:

```
Move these 10 files to `formatDay()` (docs/dates.md, read it first, 40 lines).
Empty date stays empty: formatDay(null) -> "". 9 of 140 files rely on it.
No other change. Check: npm test -- dates, and grep for the old name = 0 in these files.
Hand back: file, changed lines, anything that did not fit.
```

**Reading**: only the places that the search shows, 20 lines around. 0.9k instead of 4k.

**Check by code**: a test for empty dates, for each file. The rule now no longer depends on attention.

## 4. Trial

Portion 1 alone. 9 of 10 right. The tenth: date inside of a text for translation. Added to the brief: "Dates in translations: report, do not change."

## 5. All

14 portions, four side by side.

| | Before | After |
|---|---|---|
| Finished | 83 of 140, 31 wrong | 140, 0 wrong (6 reported and done by hand) |
| Largest window | 563k | 38k |
| Price | 61.00 | 9.40 |
| Time | 3 h 10 | 35 min |

## 6. Broken off on purpose

Portion 9 killed after 4 files. New window, brief + "done: list". Went on with the fifth. Nothing twice.

## 7. Kept

- Check in the pipeline: fixed part below 24,000 letters. In the next month it was red twice. Both times somebody had pasted in a whole guideline
- Once a quarter: skills not opened are removed

## What to notice

- No error message, no full window. It simply became worse.
- The important rule stood there. At 349k that was no longer enough.
- Smaller windows: better, 6 times cheaper, 5 times quicker.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

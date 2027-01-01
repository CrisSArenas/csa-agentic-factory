# Sources, and how they surprise

## Files

| Surprise | Protection |
|---|---|
| Arrives half | Wait for a second file (`.done`), or for a size that no longer changes |
| Comes twice, or the old one with a new name | Checksum, table of files that were taken in |
| Column moved or renamed | Read by name, compare the head, stop if something is different |
| `;` instead of `,`, other letters, `1.234,50` | Agree it, check it, give the format explicitly |
| Line breaks in texts | A real CSV reader, never `split(",")` |
| Excel has turned it: `4.7E+12`, dates, zeros gone | As text, and ask for another export |
| Last line is a sum | Recognize and compare it. That is a present |

## Databases

| Way | Good | Look at |
|---|---|---|
| Complete each time | Simple, also sees deleted ones | Up to some million rows |
| By `updated_at` | Less | Is it really set at **each** change? Deleted ones are not seen. Take an overlap of some hours |
| Log of changes (CDC) | Everything, also deleted, little load | More to run |

Ask the copy for reading, and not the main one. All tables of **one** moment, otherwise orders are missing customers.

## Interfaces of others

- Pages by mark, and not by number. Otherwise something slips through while new things come
- Limits: pauses, `Retry-After`, not 50 at once
- Store the raw answer
- "All since yesterday 0:00" in **whose** time zone?
- Key ends, form changes, address changes. Alarm before the key ends

## Late and changed things

Each source has them: returns, corrections, a cash register without a network. Ask: how late at the latest? Measure it: difference between the day of the event and the day of arrival, for three months.

```
same day 97.1%   1 day 2.4%   2-7 days 0.4%   later 0.1%
```

Then: each night the last **seven** days anew, and not only yesterday. And once a month compare the sum with the source.

## Deleted things

The most difficult one. If the source does not say it: take the list of all keys once a week, and mark what is missing. Do not delete it in your place: `deleted_at`.

## Ask before you begin

1. Who tells us if something changes?
2. Where can I see the truth, with which sum do I compare?
3. What does empty mean?
4. May these data leave there at all? Personal?
5. Who picks up the telephone at 6:00?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: a bar for a project that is eight years old

*Made up, to show the way. The project and the numbers are invented.*

## The start

A booking system, 6 people, soon two agents as well. There is a page with the title "Our quality rules", with 34 points. The last change was three years ago. In reviews, people discuss long functions. In the last half year, three things went wrong: double bookings, a key in the code, and a page that took 11 seconds on a phone.

## What must never get worse?

30 minutes with the owner. From the three failures come the first three lines. Then: "Tests must pass, and it has to be possible to build it." This makes five. Long functions are not among them. Nobody could name a harm.

## Measuring today

| What | Today | Dream | Limit at the start |
|---|---|---|---|
| Tests | 2 of 611 red | 0 | 0, the two are repaired first |
| Simple mistakes | 1,312 messages | 0 | 1,312, only downwards |
| Keys in the code | 1 old one | 0 | 0, after it was replaced |
| First load | 840 KB | 200 KB | 840 KB, only downwards |
| Double booking | no test | test | 1 test with two bookings at the same time |

## The file

```markdown
| # | What | Command | Limit | Why |
|---|---|---|---|---|
| 1 | Tests | `npm test` | all | |
| 2 | Build | `npm run build` | no error | |
| 3 | Simple mistakes | `node scripts/lint-max.js` | 1,312, downwards | |
| 4 | Keys | `python tools/factory.py gate` | 0 | Key in the code, June |
| 5 | First load | `node scripts/size.js` | 840 KB, downwards | 11 seconds, August |
| 6 | Double booking | part of 1, `booking-race.test.js` | passes | 14 customers, May |
```

## Seen failing

Each one was broken once. Number 5 stayed green: the script measured an old folder that was still lying there. On a clean copy it then failed as it should. Without this trial, line 5 would have been a decoration for years.

## Connected

Lines 1 to 6 before merging, 7 minutes in total. In `.factory/config.json` for the agents. `QUALITY.md`, the scripts and the pipeline belong to the owner.

## The first weeks

- **Week 1:** An agent adds `eslint-disable` in four places, in order to get below the limit. Caught by the review. New: a line that counts new silenced messages, limit 0. Order to the agents made clearer.
- **Week 2:** A new calendar package, 840 becomes 1,130 KB. Red. The team takes a smaller one: 870 KB, so 30 too many. Exception until the end of the month, with a name. On the 29th, an old package was removed, 790 KB. Exception deleted, new limit 790.
- **Week 5:** Wish to turn off line 6, "always slow". It took 40 seconds because of fixed waiting. Repaired: 3 seconds.

## After three months

| | Start | After 3 months |
|---|---|---|
| Messages | 1,312 | 704 |
| First load | 840 KB | 410 KB |
| Open exceptions | | 1 |
| Double bookings | 14 customers | 0 |

Nobody had a "quality week". Each change only made a small part better: 1,312 - 704 = 608 messages fewer.

The page with the 34 points was deleted. Four of them became questions for the review.

## What can be learned

- The lines came from real failures. So nobody had to be convinced.
- Today's value as the limit made it possible to begin at once.
- The most useful hour was the one in which everything was broken on purpose.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

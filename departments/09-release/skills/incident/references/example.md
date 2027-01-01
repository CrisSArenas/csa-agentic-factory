# Example: checkout is down for 31 minutes

*Made up, to show the way. The shop, the names and the numbers are invented.*

## The course

| Time | What happened |
|---|---|
| 10:18 | Version 5.2.0 goes out. Checks green |
| 10:20 | First failed payment |
| 10:24 | Alarm: payments for each 10 minutes below the usual range |
| 10:26 | Ana takes the lead. **Level 1**: nobody can pay. Jo works, Sam informs |
| 10:28 | Changes of 24 hours: version 10:18, nothing else |
| 10:29 | Decision: back. "We search afterwards." |
| 10:31 | Jo has no right for it. Who has? Nobody knows at once |
| 10:35 | Message on the page |
| 10:42 | Owner reached, right given |
| 10:44 | Logs saved, then 5.1.3 on the first of six servers |
| 10:47 | The first one is fine, the others follow |
| 10:51 | Errors at 0.3 percent, as before. Jo pays with a test card: works |
| 11:30 | Calm for 39 minutes. All-clear |

From the first error to the limit: 10:20 to 10:51, 31 minutes. Of these, 11 were lost with the search for a right (10:31 to 10:42).

## The temptation

At 10:30, Jo had an idea about the cause: "I think it's a setting, I can add it in two minutes." Ana: "Could be. First back, then you look." The idea was half right: the setting was missing, but also the new name was wrong in the program. "Two minutes" would have become a second attempt.

## The damage

About 4 orders each minute are usual, 31 minutes: about 124 were not placed.

And 9 payments were **charged, without an order**: the money was taken, and then the error came. Found by comparing both lists. Second person looks at it, then 9 orders created by hand, 9 mails written. Two customers had already ordered again. They got their money back.

Without step 7, these 9 would have become 9 angry calls.

## The chain

1. Empty setting, because it was renamed and only entered in the test system
2. The program starts without it, and only notices at the first payment
3. Tests set the value themselves
4. The release was finished after "all servers are running". Nobody tried to pay
5. The right to go back belongs to one person, and this stood nowhere

## Improvements

| # | What | Strength | Owner | Until |
|---|---|---|---|---|
| 1 | Program checks all settings at the start | strong | Jo | 19 Jan |
| 2 | After each release, a payment with a test card, automatically | medium | Sam | 26 Jan |
| 3 | Going back: three people may do it, one button, tried each month | strong | Ana | 22 Jan |
| 4 | Compare payments with orders each hour, alarm at a difference | medium | Jo | 2 Feb |

Proposed and left out: "More care when renaming." This is no improvement, but a wish.

## Where we were lucky

- The alarm for payments was only three weeks old. Errors alone had not rung: a failed payment was recorded as "customer stopped".
- It was a weekday. On Saturday, the owner is often not reachable.

## After a month

All four done. In the second trial of going back, it failed: a migration in between. So the rule came: each release says if going back is possible.

## What can be learned

- Going back took 7 minutes (10:44 to 10:51). The other 24 went into noticing, deciding and looking for a right.
- "First back, then search" was the best decision of the day.
- The silent damage was smaller than the loud one, and worse for the trust.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

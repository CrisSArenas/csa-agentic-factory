# Example: the switch-over that took nine minutes

*Made up. The arithmetic is real.*

## 1. The belief

A booking system for doctors. Database with a second copy in another zone, 900 more each month. In the offer to customers: "Switches over automatically in below 60 seconds." Nobody has ever seen it.

## 2. On paper first

Six people, each one alone: "The main database dies at 10:00. What happens?"

| Answer | How many |
|---|---|
| "About 30 seconds of errors, then good" | 4 |
| "Someone must restart the program" | 1 |
| "I don't know" | 1 |

The one who said "restart" had been there in 2023. So the sentence:

> If the main database switches, bookings fail for **at most 60 seconds**. Then everything works **without a hand**. The alarm rings within 3 minutes.

## 3. In the test environment

With artificial load: 20 bookings a second. Limit: none, because it is test. Button: "failover".

| Time | |
|---|---|
| 10:00:00 | Button |
| 10:00:34 | Database: "I am here again" |
| 10:01:00 | All bookings fail still |
| 10:04:00 | Still |
| 10:09:10 | Suddenly good |

**9 minutes 10 seconds**, and the database needed 34 of them.

And the alarm? 10:11. "Resolved by itself", the on-call person would have thought.

## 4. Why nine?

| Theory | If true, I would see | Found |
|---|---|---|
| The name still leads to the old one | `dig` shows the old address | No. New after 31 s |
| The program remembers the name | Connections to the old address | **Yes**, in all 4 copies |
| The dead connections are not noticed | They hang without an answer | **Yes** |

Two at once. The library asks for the name only when it makes a **new** connection. And it makes new ones only when the old ones end. These do not end: the old machine is gone, and does not say goodbye. The system waits until TCP gives up. With the settings there: about nine minutes.

## 5. Repair

```
connect timeout          3 s
socket (read) timeout   10 s         before: endless
validation before use    on
maximum age of a connection  10 min  before: endless
retry for reading, once
```

Five lines. Bookings are not repeated by themselves, unless they carry a number that makes them unique. This number came a week later.

And the alarm: no longer "database does not answer" (it does!), but "share of failed bookings".

## 6. Again

| | First | Second | Third, with number for bookings |
|---|---|---|---|
| Errors, duration | 9 min 10 s | 41 s | 38 s |
| Failed bookings | 11,000 | 820 | 190 |
| Alarm after | 11 min | 2 min | 2 min |
| A hand needed | no, but nobody would have waited | no | no |

9 min 10 s x 20 a second = 11,000. Fits. 41 x 20 = 820.

## 7. Production

Two weeks later, Tuesday, 6:30. At this time, 1 booking in 3 seconds. Support knows it, one person holds the stop (there is none for a switch-over! So: the way back was to switch again, and the page "one moment please" was ready).

36 seconds. 11 failed bookings, all reading. Nobody called.

Since then each first Tuesday of the month. After half a year, one was red: a new service with the old settings. Found in a quiet minute, and not on a Saturday.

## What to notice

- The database kept its promise. The **program** did not.
- Four of six were wrong, and were sure.
- The sentence had numbers. Without them, somebody would have said: "It came back. Good."
- The first find was the most expensive nine minutes that never happened.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

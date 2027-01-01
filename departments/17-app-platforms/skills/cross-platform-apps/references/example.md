# Example: two apps, one logic

*Made up. The arithmetic is real.*

## 1. The start

A ticket app for local trains. Two native apps, 4 people for iOS, 4 for Android, eight years old. Proposal: "Rewrite in Flutter, then we need only half."

What hurts? Asked both teams and support:

| | |
|---|---|
| The same price is **different** in both apps | 61 complaints in the last quarter |
| Each new tariff takes two months, twice | 5 a year |
| Look, speed | Nobody complains. 4.7 stars |

So not the screens hurt. The **rules** hurt.

## 2. Look at the rules

Price calculation: 11,000 lines in Swift, 13,000 in Kotlin. Zones, times, children, dogs, bicycles, holidays of 3 states. Written twice by different people, from a PDF with 94 pages.

400 random journeys through both: 23 with different results. 5.75%. And who is right? In 14 cases iOS, in 6 Android, in 3 **none**.

## 3. Ways

| | Work | Takes away |
|---|---|---|
| Rewrite in Flutter | 14 to 18 months | Also the good things. Camera for tickets, watch and wallet are native anyway |
| Calculate on the server | 3 months | But: people buy in the tunnel without network |
| **One common core** with Kotlin Multiplatform | 4 months | The double rules |

The third. Kotlin exists already, and Swift can use it as a library.

## 4. First a small piece, three weeks

Not the price. Only "is today a holiday in state X?". Goal: does it build in both pipelines, can iOS people debug it, how large is it?

| | |
|---|---|
| iOS app gets larger | 2.4 MB |
| Build time iOS | +70 s, then from the cache +5 |
| What annoyed | Errors from Kotlin come badly into Swift. So: results as types, and nothing is thrown over the border |

The iOS team was sceptical. After three weeks: "Acceptable. But we want to be able to write in it." So both teams own the core, and not the Android people alone.

## 5. The price

The 94 pages became a table of 1,900 **examples** first, checked by the tariff department: journey, time, age, price. That was the largest part of the work: seven weeks. Then the core, until all 1,900 fit.

Silent for four weeks: the old one counts, the new one calculates beside it.

| | |
|---|---|
| Prices calculated | 2.1 million |
| Different | 4.9% |
| Of these, new one right (samples of 300) | 297 |
| New one wrong | 3: night of the change of the clock |

## 6. After

| | Before | After |
|---|---|---|
| Complaints about different prices, a quarter | 61 | 2 |
| New tariff | 2 months x 2 | 9 days, once, mostly the examples |
| Lines | 24,000 | 7,800 |
| People | 8 | 8. They now build what was waiting for two years |
| Screens | Native | Native |

Shared code: 22%. Nobody was disappointed about this number, because it was never a goal.

## 7. One year later

Settings and help: 14 simple screens, twice. Now tried with Compose Multiplatform on both. Good on Android. On iOS, people with VoiceOver had trouble in two places. Decision: no. It stays native. "Together" is a tool, and not a belief.

## What to notice

- The proposal was for the screens, and the pain was in the rules.
- The 1,900 examples were worth more than the common code.
- A small harmless piece first has answered all questions of the sceptical ones.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

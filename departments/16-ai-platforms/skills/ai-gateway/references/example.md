# Example: 23 keys, and one Sunday

*Made up. Prices are made up. The arithmetic is real.*

## 1. Monday, 9:00

The bill of the weekend: 8,140. A normal one: 300. Who was it? There are 23 keys at two makers, with names such as `test`, `test2`, `max_neu`. Max left in autumn.

Found after five hours: an agent that sorts documents. A PDF of 400 pages could not be read. It tried again. And again. 31 hours, 9,400 calls, each with the complete history.

```
9,400 calls, 210,000 tokens on average = 1,974 million x 4.00 = 7,896
```

Plus 244 for the rest: 8,140. Fits.

## 2. What do we need?

| Need | Now? |
|---|---|
| Who spends what | Yes |
| A stop | Yes |
| Key off within a second | Yes |
| Changing makers by a mouse click | "Nice". Later |
| Filter for personal data | Later, first the rules |

Three. Not eleven.

## 3. Built in eight days

LiteLLM, two copies, in the own cluster, version fixed, own database. Nobody from outside can reach it.

- 23 keys become 14 programs, and 6 belong to nobody
- Names: `fast`, `standard`, `strong`, `private`
- Each program: owner, limit for the day, limit for the month
- The two makers each have a hard limit too, 30% above

One thing nearly failed: the largest program uses cache marks, and went from 84% cached to 0%. The gateway translated into another form. Since then, it uses the original way. 84% again. Without looking at this number, we would have paid **four times** as much for "saving".

## 4. Moving

Two programs each day. Old keys off at the end, one each hour. Who shouts?

| Key | |
|---|---|
| `test2` | Nobody |
| `max_neu` | The sales department: an Excel macro. With prices for customers in it, sent to a private account of Max. That was an evening for the person for data protection |
| 4 others | Nobody |

## 5. The test

| Test | Expected | |
|---|---|---|
| Limit 1, then 50 calls | Stops | After 1.20. Some were still running |
| Maker A blocked by firewall | `standard` goes on through the cloud | 4 s, then yes |
| `strong` has no fallback | Clear error | yes |
| One copy off | Nothing noticed | yes |
| Database off | New keys impossible, others go on | yes |
| Extra time | Below 20 ms | 7 ms at half of the calls, 18 at p95 |

## 6. The same Sunday again

Ten weeks later: the document agent, another PDF. 20:14 message "80% of the day". 20:31 stop, at 60. On Monday, one person looked at it with a coffee.

And the real repair was in the agent: after three times the same error, it puts the document aside. The gateway is the net, and not the cure.

## 7. The report on Mondays

| Program | Week | For each task | Cached | |
|---|---|---|---|---|
| Support answers | 410 | 0.021 | 84% | |
| Documents | 190 | 0.38 | 12% | **Why so little?** |
| Search | 95 | 0.002 | 0% | fine, short |
| 11 others | 130 | | | |
| **Sum** | 825 | | | Bill of the makers: 841, difference 1.9% |

The line with the question: date in the first line of the prompt. Repaired in ten minutes. 190 became 70.

## What to notice

- The Sunday cost 8,140. The gateway cost eight days. But the report pays for it each week.
- "Saving" nearly became four times as expensive, because of a translation.
- Key `max_neu` was the worst find, and it had nothing to do with money.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

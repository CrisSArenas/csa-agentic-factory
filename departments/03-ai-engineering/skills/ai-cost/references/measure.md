# Where does it go?

## One line for each call

```json
{"at": "...", "feature": "support_agent", "run": "r_91", "step": 7, "model": "...",
 "input": 3100, "cache_read": 41200, "cache_write": 900, "output": 620, "thinking": 310,
 "stop": "tool_use", "ms": 4100, "ok": true}
```

The fields have other names at each provider. And look up: is "input" **with** or **without** the part from the cache? It differs, and whoever guesses calculates double.

No text of users in it.

## Cut the input into parts

Take 20 typical calls, count each part by the counter of the provider:

| Part | Tokens | x calls a day | Share |
|---|---|---|---|
| Instructions | 2,100 | 40,000 | 7% |
| Descriptions of 34 tools | 9,800 | 40,000 | 33% |
| History | 6,200 | 40,000 | 21% |
| Results of tools | 11,400 | 40,000 | 38% |
| Question | 90 | 40,000 | 0.3% |

Mostly the surprise is here. The question is never it.

## History grows with the square

Each step adds `d` tokens, beginning `b`. Sum of input over `n` steps:

```
n x b + d x n x (n - 1) / 2
```

b = 10,000, d = 2,000:

| Steps | Sum of input |
|---|---|
| 10 | 190,000 |
| 20 | 580,000 |
| 40 | 1,960,000 |

Twice as many steps = more than three times the price. So: fewer steps, smaller results, start anew with a summary.

## Who uses it?

Sort users by price. Often 1% makes 30 to 50%. Is it a person, a test, a loop, abuse? Price in the middle and for the largest: both on the page.

## Compare with the bill

Sum of your lines against that of the provider, for a day. 20% missing? Another key, a test, tools that cost by themselves (search), a repeat in the library that you do not see.

## Price of a result

```
agent for invoices, week 18
calls 41,200   cost 412.00   runs 2,900   usable results 2,310
price of a run 0.142     price of a RESULT 0.178
```

If a change lowers the run to 0.11 and the usable ones to 1,500, then the result costs 0.213. More expensive.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Reusing the beginning

Checked on 2027-01-01: [Claude prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching), [Gemini context caching](https://ai.google.dev/gemini-api/docs/caching). Prices, shortest length and how long it is kept differ, and change. Look them up.

## The idea

If the beginning of a request is **exactly** the same as shortly before, the provider does not have to read it anew. This part then costs a fraction, mostly a tenth or less, and it is faster. The comparison goes from the front, and ends at the first different sign.

So order everything from "never changes" to "always changes":

```
1 descriptions of tools       same for all
2 instructions                same for all
3 knowledge, examples         same for a feature
4 history                     grows at the end only
5 now: time, user, question   new each time
```

## What destroys it

| | |
|---|---|
| Time or date with seconds at the top | To the end. Or only the day |
| Name of the user in the instructions | To the end |
| Tools in another order each time, or different ones | Fixed order, sorted |
| JSON with changing order of keys | Sort |
| Old history shortened or changed | Everything behind it is new. Seldom, and then once properly |
| Model or certain settings changed in between | Own cache each |
| Too short | There is a minimum |
| Too long a pause | It is kept for minutes, at some for longer, with a surcharge |

## Is it worth it?

Some providers ask a surcharge for the first writing. Example with 1.25 for writing and 0.1 for reading:

| Same beginning used | Without | With |
|---|---|---|
| 1 time | 1.0 | 1.25 |
| 2 times | 2.0 | 1.35 |
| 10 times | 10.0 | 2.15 |

From the second use on it pays, if it comes before the time is over.

## Check whether it works

Two equal requests one after the other. Second one: does the answer name a number of tokens read from the cache? 0 = something at the front is different. Then write both requests as text and compare:

```
diff <(jq -S . request1.json) <(jq -S . request2.json) | head
```

Then as a number in use: share of input that came from the cache. In an agent with many steps, more than 80% is normal. Fell from 85 to 10% since Tuesday? Look at the release of Tuesday.

## Many at the same time

20 parallel requests with the same new beginning: nobody has written it yet, all pay in full. Send one first, then the others.

## Not the same: storing answers

Same question -> stored answer, without a model. Only if the same right, same data, same language, same state. Key contains all of it. An answer with data of Ana must never go to Ben.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: the word "EU"

*Made up. Prices are made up. The arithmetic is real.*

## 1. The demand

An insurance company wants to summarize letters with medical data. 40,000 a day. The person for data protection writes: "Processing only in the EU. Nothing is stored. Nobody else sees it."

The supplier says: "No problem, we use region Frankfurt."

## 2. Reading, and not believing

In the code: `modelId = "global. ..."`. The call **goes to** Frankfurt. And from there, it is calculated where there is room. In the world.

| What was believed | What it is |
|---|---|
| "Region Frankfurt" | Region of the door, and not of the calculation |
| "Nothing is stored" | The log of calls is on, with contents, into a bucket, without an end |
| "Nobody else" | The bucket is readable for 41 people of technology |

Nobody had lied. Three people had each known one part.

## 3. What is possible?

| Kind | Place | Price | Limit, tokens a minute |
|---|---|---|---|
| Global | World | 100% | 4 million |
| EU | Regions in the EU, listed on the page | 110% | 1 million |
| Only Frankfurt | One region | not offered for this model | |

(Made up.) Question to the person for data protection: is a list of seven EU regions enough? Yes, in writing.

## 4. Does the limit hold?

40,000 letters, 80% between 8:00 and 12:00: 32,000 in 240 minutes = 133 a minute. Each 3,000 in, 300 out.

```
133 x 3,300 = 439,000 tokens a minute       below 1 million. Good?
```

But `max_tokens` was 8,000, and counts at the start:

```
133 x (3,000 + 8,000) = 1,463,000           above 1 million
```

With `max_tokens = 800`: 133 x 3,800 = 505,000. Half of the limit. Longest real answer in 2,000 letters: 612. So 800 is fine, and "cut off" has a way: once more with 2,000.

## 5. Is it urgent?

Who reads the summary? The clerk, when they open the letter. 70% are opened on the next day. So these as a batch at night, for half the price.

```
In: 40,000 x 3,000 = 120 million. Out: 12 million. List price 2 and 10:  240 + 120 = 360 a day
70% at half:     252 x 0.5 = 126
30% normal:      108 x 1   = 108
                 234 x 1.10 (EU) = 257 a day
```

Instead of 360 x 1.10 = 396.

## 6. Built

- Role: may call **only** the EU profile of this one model. Everything global is refused by policy for the whole company
- Log of calls: only numbers, no contents. Ten letters a day for checking quality, with the name removed, 14 days, 3 readers
- Entrance by private endpoint
- Way for 429: pause, then the queue for the night
- Page for data protection: seven answers, each with link and date

## 7. Tests

| Test | Expected | |
|---|---|---|
| Call with `global.` | Refused | yes |
| Call from a laptop, outside of the network | Refused | yes |
| 200 letters at the same second | No letter lost | 14 went to the night queue |
| Search in all logs for an invented name | Nothing | **Found once**: in the error log of the program |

The last one: when an error happened, the program wrote the complete request. That is where such data mostly leak. Repaired, and the log deleted.

## What to notice

- "Frankfurt" was the door, and not the room.
- One number, `max_tokens`, decided if the cheaper limit was enough.
- The leak was not in the AI service at all. It was in the error log.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

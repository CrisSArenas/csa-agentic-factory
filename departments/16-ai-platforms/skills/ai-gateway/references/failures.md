# AI gateway failures: sign, cause, proof, repair

## A. Something is lost on the way

| Sign | Cause | Repair |
|---|---|---|
| Cache at the maker is always 0 | The gateway adds something at the front (time, id), sorts anew, or changes between keys | Compare the request that **leaves** with the one that came |
| Streaming comes in one piece | It collects. Or a proxy in front does | Switch off buffering |
| `thinking`, `cache_control`, unknown field refused or swallowed | Translation into another form | Original way without translating |
| Error of the maker becomes 500 | The text is lost | Pass on code, text and request id |
| A new model: "unknown" | Its list is older than the model | Update, or entry by hand |

## B. Repeating by repeating

SDK 3 x gateway 3 x fallback 2 = 18 calls for one question, and each one costs. One place repeats. The others: 0.

## C. Numbers do not fit

| Difference | Cause |
|---|---|
| Report lower than the bill | Calls without the gateway: old keys. Ask the maker for use by key |
| | Streaming broken off: tokens were made, and not counted |
| | Thinking, tools with a price for each call, writing into the cache |
| Report higher | Price for cached tokens not known. Batch discount |
| A little | Price table old. Date at each price |

Tokens are counted differently: at one maker, `input_tokens` **contains** the cached ones, at another it does not. The script knows both.

## D. The limit did not stop

- It counts each hour, and the loop was ready after 10 minutes.
- Limit at the team, and the key had none.
- Two copies, each one counts for itself.
- The price of the new model was missing: 0.
- It "stops", and the program repeats forever. Own code (402 or 403, not 429).

## E. Everything is down, because the door is down

Once a quarter: switch off one copy. The store for limits. The admin page. What happens? If you don't dare to do that, this is the answer.

And: at whom do you look first when "AI is slow"? So the log separates the time of the maker and your own.

## F. Fallback that hurts

Maker B answers, and the answer has another form: the program breaks. Or 30% worse, and nobody notices for two weeks. Share of fallback as a number with an alarm, and the test set on **both**.

## G. Data

- Error log with the complete request. The most frequent leak.
- Support of the gateway service can see contents. In the contract?
- Filter for names makes `[NAME]` out of things that are none, and the answer gets wrong.
- Cache across customers. Key with the customer, or off.

## H. Around it

Developers use private keys, because the official way takes a week. Key in five minutes, by themselves, with a small limit. Then the door is used.

## I. A key was stolen

Off at the gateway: one second, for this one program. That is the largest advantage of all. Keys of the makers stay. Log: from where, what, how much. `security-incident`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

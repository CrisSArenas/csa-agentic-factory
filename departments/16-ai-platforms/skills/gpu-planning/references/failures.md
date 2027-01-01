# GPU failures: sign, cause, proof, repair

## A. Out of memory

| When | Cause | Repair |
|---|---|---|
| While loading | Weights do not fit. Or another program is on the card | `nvidia-smi`. Fewer bits, more cards |
| Directly after | Not even one conversation fits at full length | Smaller `--max-model-len` |
| Only at load | Too many at the same time | Smaller number. A good server waits instead of dying |
| After hours | Pieces of memory (fragments), pictures or adapters of different size | Update, limits for size, restart as a bandage |
| In training, in the middle | One very long example | Sort by length, cut. Smaller batch with collecting (`gradient accumulation`), `gradient checkpointing` |

`CUDA out of memory. Tried to allocate 20 MiB`, and much is free: fragments, or a limit for the process.

Memory of the card is not memory of the machine. And the machine needs room too: for loading about the size of the weights.

## B. Slow

1. Is it on the card at all? `nvidia-smi` shows 0%? Then it runs on the processor.
2. Use 100% and slow: the number only says "something is running". Look at power (W) and tokens a second.
3. One user is slow: speed of the memory. Fewer bits help **twice**: less to read.
4. Many are slow: too many at the same time, or long inputs. Waiting line, cache for equal beginnings.
5. Several cards: how are they connected? Over the normal bus instead of NVLink, sharing can be slower than one card.
6. Heat: `nvidia-smi -q -d PERFORMANCE`. Cards slow down by themselves.
7. Part of the model lies in the normal memory ("offload"): 10 to 50 times slower.

## C. Answers are strange

Only since fewer bits? Compare with 16 bit, same examples. Wrong chat template: the model gets other marks than it knows. This is the most frequent cause at own servers. Or a different version of the tokenizer.

## D. The card waits

Busy 8%. The most frequent failure of all, and it is a failure of planning.

- Several small models on one card
- Batch work at night: summaries, embeddings, tests
- Off at night, with a start before 7:00
- Back to an API. That is no shame

## E. Nobody gets a card

Region or kind is sold out. Ask for other regions, older kinds, other providers. For a fixed date: reserve weeks before. And a plan B: the same open model at a provider with a price by token. Same form of the API, one address to change.

## F. The forgotten machine

8 cards, rented on Friday for "a quick test", found on the 30th. 20 an hour x 24 x 25 days = 12,000. So: end time at the start, alarm by price on the same day, and everybody in the team sees the list.

## G. The error of the card itself

`Xid` in `dmesg`, results with `NaN`, one of eight is slower. Count by number of the error, take it out, give it back. With long training: save every 30 minutes, and try if it can be **loaded** again.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

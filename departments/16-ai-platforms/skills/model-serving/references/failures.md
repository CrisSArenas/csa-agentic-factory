# Serving failures: sign, cause, proof, repair

## A. Slow: which half?

| | First word late | Words come slowly |
|---|---|---|
| Cause | Waiting line, or long inputs | Too many at the same time, or the card is too slow |
| Look at | `num_requests_waiting`, length of the input | Number running, tokens a second for one |
| Repair | Limit, more copies, prefix cache, shorter inputs | Lower `max-num-seqs`, fewer bits, quicker card |

All at once slow, each few minutes, for some seconds: somebody sends 80,000 tokens. Limit for length, own queue for long ones, pieces.

## B. It throws people out

Log: `Sequence group ... is preempted`. Memory for conversations is full. Somebody is stopped, and begins **again**. Looks like a hanging answer. Under load, it gets worse by itself. Lower `max-num-seqs` or `max-model-len`, or more memory.

## C. It dies

| Sign | Cause |
|---|---|
| At the start, out of memory | Another program holds the card. An old process after a crash: `nvidia-smi`, **look whose it is**, ask, then end it |
| Killed without a message | Memory of the **machine**, or `/dev/shm` too small in the container: `--shm-size`, `--ipc=host` |
| After an update | Driver, CUDA and image do not fit |
| `Xid` in `dmesg` | The card itself |
| Ready after 9 minutes, and killed at 5 | The startup check is too impatient |

## D. Wrong answers, only on the server

- Template: the server uses the one in the tokenizer. Is it there, and right? Compare the finished text (`/tokenize`, or log of the request in test).
- `/v1/completions` instead of `/v1/chat/completions`.
- Other temperature: the server takes `generation_config.json`. Clients send their own.
- Compressed version behaves differently.
- Thinking is in the answer, or is missing: `--reasoning-parser`.
- Tools come as text: `--enable-auto-tool-choice` and the right `--tool-call-parser`.
- Answers differ with the same seed: batching changes the last digits. Normal.

## E. Prefix cache does not help

Number: `vllm:prefix_cache_hits_total / vllm:prefix_cache_queries_total`. Low? Something changing stands at the front: date, name, number of the user. Or several copies, and the conversation goes to another one each time. Or the memory is so full that old things are thrown away at once.

## F. Scaling too late

Wave at 9:00, new card ready at 9:08, all are annoyed. Start before, by plan. Model on the local disk or in a cache volume. Or buy the first ten minutes from a provider by token: the gateway sends over there when the line gets long.

## G. It is measured well, and felt badly

Total of 5,000 tokens a second, wonderful. But each one gets 4. People read about 5 words a second: below about 10 tokens, it feels slow. Report for **one** user, p95, and the total.

## H. Somebody else uses it

Use at 3:00, no employee awake. Port 8000 open to the world. There are machines that look for such servers all day. Close it, look at the log, and call `security-incident`: what did they send, and did they get further?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

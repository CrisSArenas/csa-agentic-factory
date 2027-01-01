# Example: red, each day at eleven

*Made up. The arithmetic is real.*

## 1. The complaint

> "Each day around eleven, Kubernetes kills our pods. 'Liveness probe failed.' Processor at 15%. We have already given it four times the memory."

FastAPI, 6 pods with one process each.

## 2. The checker

```
$ python3 scripts/service_check.py src/
HIGH    src/reports.py:41    requests.get blocks the event loop in async def build_report
HIGH    src/reports.py:41    requests.get has no timeout
HIGH    src/reports.py:58    time.sleep blocks the event loop in async def build_report
MEDIUM  src/prices.py:12     default value of 'seen' is shared by all calls
MEDIUM  src/jobs.py:77       datetime.utcnow() has no time zone
```

`build_report`: asks a foreign service for 40 numbers, one after the other.

## 3. Does it fit to eleven o'clock?

Log: `POST /reports`: 38 a day, 31 of them between 10:50 and 11:20. Before the meeting of the sales department.

```
40 calls x 0.7 s = 28 s, in which this process can do NOTHING else
liveness: each 10 s, patience 1 s, 3 times -> dead after about 30 s
```

Two reports after each other in the same pod: 56 s. The pod is killed. Its load goes to the 5 others, and one of these also gets a report. Then the circle.

Proof: `py-spy dump` at 10:58: main thread in `requests.get`, in all 6.

## 4. Smallest repair, on the same day

One word: `async def` becomes `def`. FastAPI then runs it in a thread. The loop stays free. Plus `timeout=5`.

| | Before | After |
|---|---|---|
| `/health` during a report | 28 s | 3 ms |
| Report | 28 s | 28 s |
| Pods killed at 11 | 4 to 9 | 0 |

The report is as slow as before. But nobody else suffers.

## 5. Then the right one

```python
async def build_report(ids: list[str], client: httpx.AsyncClient) -> Report:
    limit = asyncio.Semaphore(8)

    async def one(item: str) -> Row:
        async with limit:
            answer = await client.get(f"/numbers/{item}", timeout=5)
            answer.raise_for_status()
            return Row.model_validate(answer.json())

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(one(i)) for i in ids]
    return Report(rows=[t.result() for t in tasks])
```

40 / 8 x 0.7 = 3.5 s. Why 8? The foreign service allows 10 at once.

`time.sleep(2)` in line 58 was a waiting "because it sometimes fails". With a look: the service answers 429. Now: one repeat after the time that it says.

## 6. And the two others?

`prices.py:12`:

```python
def unique_prices(rows, seen=set()):
```

The set is kept over all calls. A price that was there once is **never** shown again until the next restart. Since the pods no longer die each day, it would have got worse! For two years, the daily crash had hidden this fault.

Tested with two calls after each other: the second one is empty. Repaired: `seen=None`.

## 7. After two weeks

| | |
|---|---|
| Pods killed | 0 |
| Report p95 | 4.1 s |
| Memory back to the old value | -75% |
| New in the pipeline | The script, and lint rules of `ruff` for async |

## What to notice

- Processor 15%, and still full: **one** loop was waiting.
- The first repair was one word, and bought time for the right one.
- A daily restart can hide a fault. After a repair, look for what now comes to light.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

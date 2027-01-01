# Python failures: sign, cause, proof, repair

## A. It hangs

`py-spy dump --pid PID` shows where each thread stands. It does not stop the program (needs rights; ask in production).

| You see | Means |
|---|---|
| `recv`, `read`, `connect` | Waits for somebody, without an end time |
| `acquire` in two threads | They wait for each other |
| `QueuePool limit ... timeout` | Sessions are not given back, or are too few |
| Main thread in `time.sleep`, `requests`, a large `json.loads`, in an async program | The loop is blocked |
| Everything in `wait` | All workers are busy, look at the others |

Loop blocked? `PYTHONASYNCIODEBUG=1` writes "Executing ... took 2.3 seconds".

## B. Slow

1. Processor quiet: waiting. Count questions to the database, time of calls to others.
2. Processor busy: `py-spy record -o flame.svg --pid PID --duration 30`. Widest block.
3. Typical: `x in list` in a loop (make a `set`), text put together with `+=`, a pattern compiled again and again, Pydantic over 100,000 lines, `pandas` with `iterrows`.
4. Slow start: `python -X importtime`. Large imports only where they are needed.

## C. Memory

- Rises and stays: cache without an end (`lru_cache(maxsize=None)` at a method also holds the object), global lists, a large file read at once. `memray`, or `tracemalloc` with two pictures.
- Rises with the number of workers: each process has its own copy. Load large things before the fork, or fewer workers with threads.
- A job that runs for days: let workers end after N tasks. A bandage, and a good one.

## D. Imports and packages

| Message | Cause |
|---|---|
| `ModuleNotFoundError`, and it is installed | Other Python. `python -c "import sys; print(sys.executable)"` |
| `ImportError: cannot import name ... (most likely due to a circular import)` | Common part out, or the import into the function |
| Your file is called `random.py`, `types.py`, `email.py` | It hides the one of Python |
| `No matching distribution found` | Package does not know this version of Python or this processor |
| Builds C code for minutes | No ready wheel. Other version, or not Alpine |
| Works on your computer | Lock file not used, or data files not in the package |

## E. Wrong results without an error

- Default value `[]` or `{}`: shared by all calls.
- Variable in a loop inside a `lambda`: has the last value for all.
- `is` instead of `==` with numbers and texts.
- Time: naive and with a zone mixed. Inside always UTC with zone: `datetime.now(timezone.utc)`.
- `float` for money. `Decimal` from **text**, or cents.
- A generator was read twice: the second time it is empty.
- `assert` for checks of inputs: gone with `-O`.

## F. Async

- `RuntimeWarning: coroutine ... was never awaited`: nothing has happened.
- `asyncio.create_task` without keeping it: it can be thrown away in the middle. `TaskGroup`.
- Blocking in async is needed: `await asyncio.to_thread(f)`.
- Cancelling is swallowed: `except Exception` is fine (it does not catch `CancelledError`), bare `except:` not.
- 10,000 at once: `asyncio.Semaphore(50)`.

## G. Web

- FastAPI: 422 is the check. The body says which field.
- Django: `DisallowedHost`, CSRF behind a proxy: `CSRF_TRUSTED_ORIGINS`, `SECURE_PROXY_SSL_HEADER`.
- N+1 in Django: `select_related`, `prefetch_related`. In SQLAlchemy: `selectinload`. Show questions while testing.
- `DEBUG=True` in production shows settings to strangers.

## H. Jobs and queues

| Sign | Cause | Repair |
|---|---|---|
| Done twice | The worker died, or the time for confirming was too short | Key for the job. Confirm only at the end |
| Long ones hold up the short ones | One queue for all, and each worker takes several in advance | Own queue, prefetch 1 |
| Disappears without an error | Result is ignored, error nowhere | Alarm for failed ones, place for failures |
| Memory rises | Worker lives forever | End after N tasks, then search |
| Runs twice each night | Two copies of the planner | Exactly one, or a lock |
| Old code works on | Workers were not restarted with the release | Part of the release |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

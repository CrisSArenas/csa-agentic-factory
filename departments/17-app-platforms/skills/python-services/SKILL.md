---
name: python-services
description: "Builds and repairs Python services, jobs and tools: project setup with uv, types, FastAPI or Django, async or threads, database sessions, settings, logging, packaging, memory and speed. Use for a new Python project, a service that hangs or is slow, 'event loop blocked', dependency trouble, import errors, GIL questions, Celery or background jobs, or upgrading Python, Pydantic or Django."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Python services

Python lets you do everything, and says nothing until it breaks. So a good service here gives itself rules: a fixed environment, types at the borders, one way for waiting, and an end time for everything that waits. Most "Python is slow" cases are one of two things: waiting in the wrong place, or asking the database 500 times.

## When to use

- A new or old service, job, command line tool in Python
- It hangs, is slow, eats memory
- Dependencies, environments, imports
- Upgrades
- For data pipelines use `build-pipeline`. For models use `mlops-pipeline`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, tests, lint, `scripts/service_check.py` | New packages, upgrades |
| | Migrations, jobs that change real data |

Never `pickle`, `yaml.load` without a safe loader, `eval`, or `shell=True` with something from outside.

## Steps

### 1. Ground

```
uv sync && uv run ruff check . && uv run pytest -q
```

`pyproject.toml` with the version of Python, `uv.lock` in git. No `pip install` into the system. Old project with `requirements.txt`: fine too, if the versions are fixed with hashes.

### 2. Look for the usual things

```
python3 scripts/service_check.py src/
```

Finds: blocking calls in `async` functions, calls without an end time, default values that change, time without a zone, swallowed errors, dangerous calls.

### 3. Async or not?

| The program mostly | Take |
|---|---|
| Waits for many things at once (APIs, sockets) | `async`, and then **everything** async |
| Normal web program with a database | Threads (`def` in FastAPI, Django). Simpler |
| Calculates | Processes, or a library in C or Rust |

One blocking call in an `async` function stops **all** users. In FastAPI: `def` runs in threads, `async def` on the one loop. If you are not sure: `def`.

### 4. Border

Pydantic for everything from outside: requests, settings, messages, answers of others. Inside: `dataclass` and types. Settings are read once at the start, and if one is missing, it does not start.

### 5. End times

`httpx.Client(timeout=5)`, database `statement_timeout`, queue, lock. `requests` waits **forever** without `timeout`.

### 6. Database

One session for each request, closed for sure (`with`, or a dependency with `yield`). Pool x processes below the limit. Look at the number of questions for each page: 1 to 10 is normal, 300 is N+1.

### 7. Work afterwards

Small and may be lost: background task. Everything else: queue (Celery, RQ, Dramatiq, arq) with a key against doing it twice, limit for tries, place for failures.

### 8. Log

`logging` with JSON, one number for each request, no `print`. Exceptions with `logger.exception`. No contents with personal data.

### 9. Start it right

One process for each core at most (`uvicorn --workers`, `gunicorn`), or one process and several containers. Ends on `SIGTERM`. Not `--reload` in production.

### 10. Prove it

Tests, type check (`pyright` or `mypy`, or the quick new ones), a real request, and the same under a little load: does the time of the small pages stay good while a large one runs?

## Done when

- A stranger starts it with two commands
- The script finds nothing, or each find has a reason
- Everything that waits has an end
- Under load, nothing blocks the others. Measured

## Common mistakes

- `def f(x, items=[])`. The list lives for all calls.
- `except Exception: pass`.
- `datetime.now()` without a zone.
- `time.sleep` or `requests` in `async def`.
- A session for the whole program.
- Money as `float`.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Versions, frameworks, tools, GIL, packaging |
| [references/failures.md](references/failures.md) | Hangs, slow, memory, imports, packages |
| [references/example.md](references/example.md) | Health check red, each day at 11 |
| `scripts/service_check.py` | Finds the usual traps. Only reads |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

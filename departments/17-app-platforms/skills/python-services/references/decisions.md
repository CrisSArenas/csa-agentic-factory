# Python decisions

## Versions

State of 2027-01-01: 3.15 is the newest (October 2026), 3.14 and 3.13 are normal in production. 3.11 and 3.12 get only security fixes. 3.10 has ended. New project: the newest for which your packages have ready-made wheels, mostly the one before the newest.

Each October a new one, each lives five years. Upgrade each year by one step: a day. Every four years: a month.

## Web framework

| | For |
|---|---|
| FastAPI | APIs, types, documentation by itself |
| Django | Pages, administration, login, much data, a team. For APIs: Django Ninja or REST framework |
| Flask | Small, old. New things rather FastAPI |
| Litestar | Like FastAPI, more in it |

Do you need accounts, an admin page and forms? Django saves months.

## Tools

| | |
|---|---|
| Environment, versions, packages | `uv`. It also installs Python itself |
| Lint and format | `ruff` |
| Types | `pyright`, `mypy`, or the quicker new ones (`ty`, `pyrefly`), if they are ready for your project |
| Tests | `pytest`, and `hypothesis` for rules with many cases |
| HTTP | `httpx` |
| Tables of data | `polars` for new things, `pandas` if it is there |

One `pyproject.toml` for all of them.

## The GIL, and free threads

Normally, only one thread **calculates** at a time. Waiting works in parallel. There is a build without this lock ("free-threaded"): officially supported since 3.14. Reasons for it: much calculating in threads on shared data. Before: do all your packages with C code support it? Otherwise they switch the lock on again. A single thread is a little slower. For a normal web service: no change.

Subinterpreters (`concurrent.futures.InterpreterPoolExecutor`, since 3.14) are a middle way between threads and processes.

## Job or queue?

| | |
|---|---|
| Each night, one thing | The scheduler of your platform |
| Some thousand small ones, may fail and come again | Queue |
| Steps with waiting for days | A system for flows (Temporal, Prefect, Airflow for data) |

Celery: known, large, many settings. Set at least: `acks_late`, `task_time_limit`, `worker_prefetch_multiplier=1` for long ones, and a result only if somebody reads it.

## How strict with types?

Strict for new folders and the border. Old parts step by step. Types on functions that are called from elsewhere bring 90% of the use. No cleverness with types that nobody can read.

## Delivering

Service: container with two stages, `uv sync --frozen --no-dev`. Tool for people: `uv tool install`, or one file with `uv run --script` and the packages in its head. Library: `uv build`, and publish with OIDC instead of a token.

## Checked

Checked on 2027-01-01: [versions of Python](https://devguide.python.org/versions/), [free threads](https://docs.python.org/3/howto/free-threading-python.html), [uv](https://docs.astral.sh/uv/), [ruff](https://docs.astral.sh/ruff/), [async in FastAPI](https://fastapi.tiangolo.com/async/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

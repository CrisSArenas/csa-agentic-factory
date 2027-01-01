# Example: from 1.9 GB to 142 MB

*Made up. The arithmetic is real.*

## 1. The Dockerfile

```dockerfile
FROM python:3.11
COPY . /app
WORKDIR /app
RUN apt-get update && apt-get install -y gcc libpq-dev vim curl git
ARG PIP_TOKEN
RUN pip install --index-url https://x:$PIP_TOKEN@pypi.corp.example/simple -r requirements.txt
ENV DEBUG=1
CMD gunicorn shop:app
```

| | |
|---|---|
| Size | 1.9 GB |
| Build after one changed line | 11 min 10 s |
| Scanner | 412 holes, 9 critical |
| User | root |
| `docker stop` | 10 s, code 137 |
| New server until it runs | 2 min 40 s |

## 2. Before the cleaning: the token

`docker history --no-trunc` shows line 6, with the token. The image lies in a registry that 140 people can read, for two years.

That comes **first**. New token, 14 minutes. The old one is dead. In the log of the package server: only known addresses. Written down in the report.

## 3. Where do 1.9 GB come from?

| Part | MB |
|---|---|
| Base | 1,010 |
| gcc, git, vim and so on | 390 |
| Python packages | 310 |
| `COPY . /app`: of these `.git` 120 MB, test data 65 MB | 195 |
| **Sum** | 1,905 |

The code itself: 4 MB.

## 4. New

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3.13-slim@sha256:... AS build
RUN apt-get update && apt-get install -y --no-install-recommends gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY requirements.lock .
RUN --mount=type=secret,id=pipconf,target=/etc/pip.conf \
    --mount=type=cache,target=/root/.cache/pip \
    pip install --prefix=/install --require-hashes -r requirements.lock

FROM python:3.13-slim@sha256:...
RUN apt-get update && apt-get install -y --no-install-recommends libpq5 \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --uid 10001 --no-create-home app
COPY --from=build /install /usr/local
COPY src/ /app/
WORKDIR /app
ENV PYTHONUNBUFFERED=1
USER 10001
ENTRYPOINT ["gunicorn", "--worker-tmp-dir", "/dev/shm", "-b", "0.0.0.0:8080", "shop:app"]
```

Two things did not work at first:

1. `ImportError: libpq.so.5`. The library was only in the first stage. `libpq5` is the small one for running, `libpq-dev` the large one for building.
2. With a read-only file system, `gunicorn` found no place for its small files. `/dev/shm` solves it.

And one thing came out in the list of packages: 22 of 61 were only for tests or not used at all. They went into a second file. 310 MB became 58 MB. The largest was a library for notebooks.

## 5. After

| | Before | After |
|---|---|---|
| Size | 1,905 MB | 142 MB |
| Build, one line of code changed | 11 min 10 s | 38 s |
| Build, new library | 11 min 10 s | 1 min 50 s |
| Holes | 412, 9 critical | 23, 0 critical with a repair |
| User | root | 10001, read-only |
| Stop | 10 s, 137 | 0.8 s, 0 |
| New server until it runs | 160 s | 14 s |

Each day about 30 builds: 30 x (670 - 38) s = 18,960 s, so more than **5 hours** of waiting each day for the team.

## 6. So that it stays

- The pipeline stops when: critical with a repair, a secret in a layer, user is root, or more than 250 MB
- Each Monday a new digest of the base as a pull request, with the tests
- The file is the template for eleven other services. Three of them had a token in the history too

## What to notice

- The size was not the worst thing. The token was.
- 412 holes, and almost all were in programs that the shop never calls.
- The quick build came from the **order** of the lines, and not from a faster machine.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

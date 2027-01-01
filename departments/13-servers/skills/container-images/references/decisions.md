# Container image decisions

## Which base?

| Base | Size, roughly | Shell | Good for |
|---|---|---|---|
| `scratch` | 0 | No | One file without libraries: Go with `CGO_ENABLED=0`, Rust with musl |
| distroless (`static`, `base`, language) | 2 to 100 MB | No | Production with Go, Java, Node, Python |
| `*-slim` of the official image | 40 to 200 MB | Yes | The normal case. Easy to understand |
| Alpine | 5 to 60 MB | Yes | Programs without prebuilt libraries. Its C library is `musl`: watch Python wheels, DNS, speed of memory |
| Images with few holes from a maker (Chainguard, Docker Hardened and others) | Small | Mostly no | Strict rules for holes. Look at price and freedom to keep versions |
| Complete image (`python:3.13`, `ubuntu`) | 80 MB to 1 GB | Yes | The build stage |

Without a shell, debugging works another way: `kubectl debug`, or `docker debug`. Practise it once.

**One** base for the company, with two or three versions, is better than the best one for each team. All share the layers, and one update repairs all.

## When is an image too large?

Size itself is a small problem. What it means is the larger one: each package is something that can have a hole.

| Language | Common goal |
|---|---|
| Go, Rust | below 30 MB |
| Node, Python | 100 to 250 MB |
| Java | 150 to 300 MB |
| With a model or a browser | 1 GB and more. Keep the model outside, if it changes at another pace |

Look with `docker history` or `dive`: the two largest layers are mostly 80% of it.

## Which tags?

| Tag | For |
|---|---|
| `1.8.3` and `git-4f2c1ab` | Each release. Never move them |
| `1.8` | For others who want the newest small version. It moves |
| `latest` | For trying out. Never in production |
| `pr-812` | Tests. Deleted after 14 days |

Switch on "immutable tags" in the registry. Deploy `name:1.8.3@sha256:...`: the tag is for people, and the digest for the machine.

## What do I do with the results of the scanner?

| Found | What now |
|---|---|
| Critical or high, a repair exists, the program uses it | Now. New base, new build |
| The same, but the program does not use it | With the next release, within 30 days |
| No repair yet | Write down. Can the package go away? |
| Middle and low | Weekly with the new base |

Do not stop the build for **everything**. After two weeks, somebody switches the check off. Exceptions are in a file, with reason and end date.

## Several architectures?

Laptops are often ARM, servers often x86, and ARM servers are cheap. `docker buildx build --platform linux/amd64,linux/arm64`. Building the other one by emulation is slow. Use a machine of each kind, or let the compiler build for the other one.

## Docker, Podman, something else?

| | |
|---|---|
| Docker | Known by everybody. The service runs as root, if not set up as rootless. Docker Desktop needs a license in larger companies |
| Podman | No service, rootless from the start, almost the same commands |
| Build in CI | BuildKit, rootless, or Buildah. Not with the socket of the host |

`docker` group on a server = root. Nobody is in it "for comfort".

## Is Compose enough?

Compose is fine for: development, tests, and **one** server with a few programs where some minutes of pause are fine. Add: `restart: unless-stopped`, limits, health checks with `depends_on: condition: service_healthy`, logs with a maximum size, and volumes in the backup.

It is not enough when: two machines, releases without a pause, several teams.

## Checked

Checked on 2027-01-01: [good habits for building](https://docs.docker.com/build/building/best-practices/), [several stages](https://docs.docker.com/build/building/multi-stage/), [secrets in a build](https://docs.docker.com/build/building/secrets/), [safety of the engine](https://docs.docker.com/engine/security/), [rootless](https://docs.docker.com/engine/security/rootless/). Sizes are rough values.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

---
name: container-images
description: "Builds container images that are small, quick to build, repeatable and hard to misuse: Dockerfile, multi-stage, cache, base images, users, secrets, scanning, signing, tags and Compose. Use when writing or reviewing a Dockerfile, for slow builds, images of gigabytes, root containers, secrets in layers, vulnerable base images, exec format error, or a container that ignores stop."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Container images

An image is a package that you will run a thousand times and look into almost never. So it must contain exactly what the program needs, no secret, and a clear answer to "which code is this?" Most bad images come from one mistake: the workshop was delivered together with the product.

## When to use

- Writing or repairing a Dockerfile or a Compose file
- The image is large, or the build is slow
- A scanner reports many holes
- "Works on my machine", and not on the server
- For running many containers, use `kubernetes-design`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Building and testing locally | Pushing to a registry |
| Scanning, looking into layers | Deleting tags or images in a registry |
| | Mounting `/var/run/docker.sock`, `--privileged`, host network. Each of these is nearly the same as root on the host |

Foreign images are foreign code. Look at who made them before you run them.

## Steps

### 1. What does the program need to run?

Not to build, but to **run**. One file (Go, Rust)? A runtime (Java, Python, Node)? Some libraries of the system? This decides the base.

### 2. Choose the base

See [decisions](references/decisions.md). In short: the `slim` version of the official image, or one without a shell (distroless). Write the version, and the digest:

```dockerfile
FROM python:3.13-slim@sha256:...
```

A tool (Renovate, Dependabot) then suggests new digests. A digest without such a tool gets old without anybody noticing.

### 3. Two stages

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3.13-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --prefix=/install --require-hashes -r requirements.txt

FROM python:3.13-slim
RUN useradd --uid 10001 --no-create-home app
COPY --from=build /install /usr/local
COPY src/ /app/
WORKDIR /app
USER 10001
EXPOSE 8080
ENTRYPOINT ["python", "-m", "shop"]
```

The compiler, the tests and the cache stay in the first stage.

### 4. Order by change

What changes seldom comes first: system packages, then the list of libraries, then the libraries, and your code **last**. Each changed line makes all lines after it new.

### 5. `.dockerignore`

`.git`, `.env`, `node_modules`, tests, local data. It makes the build quicker, and prevents the worst accidents.

### 6. No secret in any layer

Not with `ARG`, not with `ENV`, and not "copied and deleted again". Each layer stays readable. For the build:

```dockerfile
RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci
```

While running: from the platform, as a file or through an identity.

### 7. Make it stop well

`ENTRYPOINT` as a list (`["a","b"]`), and not as a line of text. Otherwise, a shell sits in front, and the program never gets the signal to stop. If it starts other programs: `tini`, or `docker run --init`.

### 8. Not as root, and nothing to write

`USER` with a **number**. Run with a read-only file system, `--cap-drop=ALL`, and `no-new-privileges`. Places to write: a volume, or `tmpfs`.

### 9. Name it

Tag with the version and the short commit. Never use `latest` in production. Labels: source, revision, date (`org.opencontainers.image.*`). Deploy by digest.

### 10. Check, sign, store

Build with `--sbom=true --provenance=mode=max`, scan (Trivy or Grype), stop on **critical holes that have a repair**, sign (cosign), and push to your own registry. Scan images again that are running: new holes are found in old images each day.

### 11. Prove it

```
docker run --rm --read-only --tmpfs /tmp --cap-drop ALL IMAGE
docker stop CONTAINER          # below 10 seconds
docker run --rm --entrypoint sh IMAGE      # should fail, if there is no shell
docker history --no-trunc IMAGE            # any secret?
```

## Done when

- It runs as a number, read-only, without additional rights
- It stops in time, and with exit code 0 or 143
- A second build without changes takes seconds
- No critical hole with a repair, or an exception with a date
- From a running container you find the commit in one step

## Common mistakes

- `COPY . .` as the first line. The cache never helps.
- `apt-get update` in its own line. The old list stays in the cache for months.
- Alpine, because it is small, and then a day of searching because of another C library.
- Several programs in one container, with a manager for processes.
- A health check that calls `curl`, which is not in the image.
- Data in the container without a volume.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Base, size, tags, scanner, Compose or more |
| [references/failures.md](references/failures.md) | Build, start, network, disk, rights |
| [references/example.md](references/example.md) | From 1.9 GB and 11 minutes to 142 MB and 38 seconds |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

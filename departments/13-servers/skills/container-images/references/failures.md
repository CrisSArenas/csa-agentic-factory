# Container failures: sign, cause, proof, repair

## A. The build

| Sign | Cause | Repair |
|---|---|---|
| Everything new, each time | `COPY . .` before installing | Lists first, then install, then code |
| The cache works locally, and not in CI | Each CI machine is empty | `--cache-to` and `--cache-from` with a registry |
| `no space left on device` | Old layers and caches | `docker system df`. With a yes: `docker builder prune` |
| `failed to solve ... not found` for a file that exists | `.dockerignore`, or the build begins in another folder | Look at the last argument of `build` |
| Builds today, and not yesterday, without a change | Versions are open (`>=`, `latest`) | Lock files with hashes, digest of the base |
| `COPY --from` brings a program, and "not found" when starting | It needs libraries that are only in the first stage, or another C library | `ldd program` in the first stage |
| 403 or 429 from the public registry | Limits for anonymous downloads | Log in, or your own mirror |

## B. It ends at once

```
docker ps -a ; docker logs NAME ; docker inspect NAME --format '{{.State.ExitCode}} {{.State.OOMKilled}} {{.State.Error}}'
```

| Code | Meaning |
|---|---|
| 0 | It was ready. The main program went into the background, or there was nothing to do. It must stay in front |
| 1, 2 | The program itself. Read its log |
| 125 | Docker could not start it: wrong option, name is used |
| 126 | Found, but not executable |
| 127 | Not found: typing error, missing in the last stage, or a script with Windows line ends |
| 137 | Killed: memory, or it did not stop within 10 seconds |
| 139 | Crash in memory. Often another C library or architecture |
| 143 | Was asked to stop, and did. That is good |

`exec format error`: the image is for another processor. `docker image inspect --format '{{.Architecture}}'`.

## C. It does not stop

10 seconds pass, and then 137. Cause: a shell is process number 1, and passes nothing on.

- `ENTRYPOINT ["program"]` instead of `ENTRYPOINT program`
- In a start script: `exec program "$@"` as the last line
- Or the program does not listen for `SIGTERM`. For process number 1, there is no default reaction

## D. Network

| Sign | Cause |
|---|---|
| Cannot be reached from outside | The program listens on `127.0.0.1` **in the container**. It must be `0.0.0.0` |
| The container does not reach `localhost` | That is itself. Other container: by its name. The host: `host.docker.internal`, or its address |
| Names of other containers do not work | The default network has no names. Make your own network (Compose does it) |
| Large answers hang | Packet size in a VPN or in the cloud. Set `mtu` of the network |
| The address range is the same as in the office | `default-address-pools` in `daemon.json` |
| **The firewall is closed, and the port is open anyway** | Docker writes its own rules before yours. Publish only on `127.0.0.1:8080:8080`, or use the chain `DOCKER-USER` |

## E. Files and rights

- `permission denied` in a volume: the number of the user does not fit. Set the owner of the folder on the host, or run with this number.
- SELinux: `:Z` at the volume for one container. Not for `/home` or `/etc`.
- Data is gone: it was in the container, and not in a volume. If the old one still exists (`docker ps -a`), `docker cp` saves it.
- A mounted folder hides what the image has there. That is why `node_modules` is "gone".

## F. The host is full

`docker system df -v`. The typical order: logs without a limit, old images, volumes without an owner.

```json
{ "log-driver": "local", "log-opts": { "max-size": "50m", "max-file": "3" } }
```

It counts for **new** containers only. `docker system prune --volumes` deletes data. First look at the list, and ask.

## G. Memory and processor

- Java, Node, Go: do they know the limit? New versions do. Check what the program **believes**: number of threads, size of the heap.
- `docker stats` shows the cache too.

## H. A secret is in the image

Found in `docker history`, or by a scanner (`trivy image --scanners secret`):

1. It counts as known. **Change it now**, and not after the cleaning.
2. Who could load the image, and since when? Registry log.
3. Build without it. Delete old tags, with a yes.
4. Is it in git too?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

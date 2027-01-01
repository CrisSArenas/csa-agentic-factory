---
name: sandbox-setup
description: "Runs agents in a closed environment so that a mistake or attack stays inside. Use before agents work alone, handle untrusted code or run for a long time."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Sandbox setup

## When to use

- Long or unattended runs.
- Code, skills or packages you do not trust.

## Steps

1. Choose the wall from the table.
2. Mount only the project, best as a copy. Never the home folder.
3. Keep secrets outside. Give short-lived tokens with few rights.
4. Close the network. Open only the addresses that are needed.
5. Limit processor, memory and time.
6. Do not run as the main administrator inside.
7. Test the wall: try to read a file outside, open a forbidden website and write to the home folder. All must fail.
8. Move the results out through git, and review them.

## Which wall

| Wall | Good for | Limits |
|---|---|---|
| Permission lists and hooks | Daily work with a person | Not real isolation |
| The agent's own sandbox | Shell commands on Mac, Linux and WSL2 | Check which tools it covers |
| Container | Unattended runs | Never share the Docker socket |
| Virtual machine | Untrusted code | More setup |

## A careful container

```
docker run --rm -it --cap-drop ALL --security-opt no-new-privileges \
  --pids-limit 512 --memory 4g --cpus 2 \
  -v "$PWD:/work" -w /work YOUR_IMAGE
```
This keeps files and power limited. It does not limit the network. Use `--network none`, or a proxy with a list of allowed addresses.

## Done when

- All three escape tests failed.
- The agent can still finish its normal work.

## Common mistakes

- Calling a list of forbidden commands a sandbox.
- Mounting folders with keys because one command needs them.
- Allowing a large website where anyone can upload. Data can leave through it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

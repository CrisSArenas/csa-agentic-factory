---
name: mcp-server
description: "Builds a server for the Model Context Protocol that other agents and apps can use safely: whether it is needed, few good tools, local or HTTP, login and rights for each call, errors a model can act on, tests, limits and versions. Use for building or reviewing an MCP server, connecting a company system to several AI apps, moving from local to remote, adding OAuth, updating to a newer protocol version, or when tools do not show up."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# MCP server

MCP is an open standard: you build the connection to a system once, and every program that speaks it can use it. That is its use, and also its danger. A server with one strong key in it gives **everybody** who connects the rights of this key. So the real work is not the protocol, which the library does. It is: which few tools, whose rights, what comes back.

Checked on 2027-01-01: specification of [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28), [Python SDK](https://github.com/modelcontextprotocol/python-sdk) version 2. Both had large changes in 2026. Look for a newer state before you begin.

## When to use

- Several agents or apps need the same system
- A server exists, and shall be looked at, moved, or updated
- Local -> for the whole team
- Tools are not shown, login fails

For one agent in one program: a normal tool (`tool-design`). For a person at a terminal: a command line program. Testing foreign ones: `mcp-audit`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Local, with test data | Reachable from outside your computer |
| | Connecting a real system, tools that change something |

## Steps

### 1. Is it needed?

Who will connect: which apps, which people? Only one: tool instead of a server.

### 2. Tools

Three to eight, by job. `tool-design` holds completely. Always in the same order: clients can then reuse the beginning of their prompt.

### 3. Local or HTTP?

| | stdio | Streamable HTTP |
|---|---|---|
| Runs | As a program of the user | On a server |
| For | Files, things on this computer | Teams, company systems |
| Login | None. Rights of the user | OAuth 2.1, each request |

### 4. Build

With the official library. [Code](references/build.md).

### 5. State

The protocol no longer has sessions (since 2026-07-28). If you need to remember something between calls: give back a handle, take it as a parameter, and check that it belongs to **this** user.

### 6. Login and rights

Token of each request checked: signature, time, **made for this server**, scope. Then the right of the person to this thing. Never pass their token on to another service. [Access](references/access.md).

### 7. Errors

What a better call could repair: tool error with text, the model reads it. Anything else: short, details only in your log.

### 8. Limits

Time, size of the result, calls for each person, and costs behind it.

### 9. Try it

In memory with the tests, with the Inspector, with two real apps, with an agent and three jobs, with a second user.

### 10. Give it out

What it can see and change, in plain words. Version. What changes, announced. Who repairs it.

## Done when

- A real agent finishes three jobs
- Without a token, with a foreign, an expired one: refused, tried
- User B does not get things of A, also not with A's handle
- Each call stands in the log, with person, tool, time, without contents

## Common mistakes

- An admin key in the server, for everybody.
- Each address of the interface as a tool.
- Listens on `0.0.0.0` without login, "only for testing".
- Error text returned as a normal result.
- Code of an example from 2025 with sessions and old names.

## Files

| Open | When |
|---|---|
| [references/build.md](references/build.md) | Server, tools, errors, tests |
| [references/access.md](references/access.md) | Login, scopes, foreign systems, attacks |
| [references/failures.md](references/failures.md) | Not shown, 401, slow, old versions |
| [references/example.md](references/example.md) | Warehouse system for 40 people |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

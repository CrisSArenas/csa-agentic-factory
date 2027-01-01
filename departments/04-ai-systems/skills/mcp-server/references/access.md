# Access

Checked on 2027-01-01: [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), [security](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices).

## Roles

Your server is the **one that checks**, and not the one that logs in. Login is done by your identity service (Entra, Keycloak, Auth0 ...). The app gets a token there, and sends it with each request.

What the server does, each time:

1. No token or a bad one: `401`, with the hint where to log in (the library does it)
2. Signature, time, issuer
3. **Made for this server?** (`aud` or `resource`). A token for another service of the company must not work here
4. Scope enough for this tool? Otherwise `403`
5. May **this person** see this thing?

```python
from mcp.server.auth.middleware.auth_context import get_access_token

def caller() -> str:
    token = get_access_token()
    if token is None or "stock:read" not in token.scopes:
        raise ToolError("You are not allowed to read stock. Ask the warehouse team.")
    return token.subject
```

## Scopes

Small to begin: `stock:read`. More only if needed: `stock:move`. Do not offer all in the list, otherwise apps ask for all.

## The system behind it

| | |
|---|---|
| Never | Pass on the token of the user that was made for you |
| Good | Exchange it for one for the other service, in the name of the user |
| Possible | Own service account with few rights, **plus** your check by person |
| Bad | Admin key in the server |

## Handles

"Basket `b_7f3a`" as a parameter. Random, with an end, stored with the user: `(user, handle)`. Having it is no proof.

## Local servers

They run with all rights of the user. The command to start it, in a settings file of a stranger, can contain anything. So: fixed version, known origin, closed box if it touches files. If it listens by HTTP on the own computer: only `127.0.0.1`, check `Host` and `Origin`, and a token. Otherwise each web page can talk to it.

## Requests into your own network

A tool takes an address (`fetch(url)`)? Then it can be sent to `169.254.169.254` or internal machines. List of allowed targets, check after resolving the name, no redirects without checking again.

## What comes back

Notes of customers, mails, pages: text from strangers goes into the window of somebody else's agent. Mark it, limit it. And do not offer reading foreign text and sending to outside in the same server without a person.

## Log

Person, tool, kind of result, time, ms. No contents, no tokens. Alarm: many refused ones, one person with 50 times as much as usual.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

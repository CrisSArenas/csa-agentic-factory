# When it does not work

| Sign | Look at |
|---|---|
| Tools are not shown | Log of the **app**. Starts it at all? Full path to `uv`, `node`. Name of the tool has strange signs |
| Starts and dies at once | Something prints to the normal output. Package missing in this environment. Start it by hand |
| Works in the Inspector, not in the app | Other version of the protocol, variables are missing there |
| `401` forever | Token is made for something else, address differs by a slash, clock |
| `403` | Scope. Does the answer say which one is missing? |
| `400`, header mismatch | Something in front changes or drops headers. Since 2026-07-28 method and name are also sent as headers |
| Breaks off after 60 s | Proxy in front. Start and check instead of long calls. A broken stream does not go on, the client asks anew |
| Worked until the update | Look at versions, below |
| Agent takes the wrong tool | `tool-design`, failures |
| With two servers of the same kind, chaos | Same names of tools. Common beginning |
| State is gone | Several copies behind the balancer, state in the memory. Into a store |

## Old and new versions

Until 2025-11-25: a handshake at the beginning, and sessions with an id in the header. Since 2026-07-28: no handshake, no session, each request stands alone, a server must be able to say which versions it speaks. The libraries speak both for a time. Check:

1. Which versions do the apps of your people speak?
2. Does your code rely on sessions? Then move it to handles **first**
3. Update the library, tests, both kinds of clients tried
4. Look at messages about things that will go away

Fix the version of the library. `latest` has broken many servers in one night.

## Slow

Measure in the tool: your code or the system behind it? Lists asked anew for each call? Give back how long a list stays valid, the client may keep it.

## Too much text

The result of one tool fills the window of a stranger's agent. Limit it in the server, say what is missing. The client cannot know it.

## Somebody saw foreign things

Switch off the tool. Log: who, what, since when? Cause is mostly: service account behind it, and the check by person is missing in **one** tool. Test for each tool: second user.

## Nobody uses it

Do people know what they can ask? Three sentences as examples in the description of the server. And: do three jobs work from beginning to end, or is the fourth step missing?

## 40 servers in the company

Who runs them, which are still used? List with owner, rights, version, last use. Without an owner: switch off, wait, delete.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

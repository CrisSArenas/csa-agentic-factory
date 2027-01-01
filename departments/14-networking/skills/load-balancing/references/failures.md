# Load balancer failures: sign, cause, proof, repair

First question for each error: **who** wrote it? The CDN, the balancer or the application? The page, the `Server` header and the logs tell it. Then look one step further inside.

## A. 502, the answer was not valid

| Rhythm | Cause | Prove | Repair |
|---|---|---|---|
| Always | Wrong port, HTTP against HTTPS, the program does not run | Ask one server directly, from the balancer | Correct it |
| Rare and random, more with little traffic | The application closes quiet connections **earlier** than the balancer | Log of the balancer: "connection reset", "prematurely closed". Compare both times | Application: longer than the balancer |
| During a release | The server stops before the balancer knows it | Times fit the release | Draining, and a short wait before the stop |
| With large headers or cookies | The answer does not fit into the buffer | "too big header" in the log | Smaller cookies. Larger buffer |
| Under load | The program dies, or its queue is full | Restarts, memory | Repair the program |

## B. 503, nobody is there

- All servers are out, because the check fails. Look at the **reason** in the list of targets: timeout, wrong code, refused.
- The check fails although the application is well: wrong path, wrong host name, a login that is demanded, redirect to HTTPS, a firewall that does not know the address of the checker.
- All at the same moment: the check tests something shared. See step 3.
- A limit of the balancer or of the protection: too many requests.

## C. 504, no answer in time

- Which request? Always the same: a slow query, an outside service. The balancer is only the messenger.
- All of them: the application has no free worker. Each one waits for the database.
- Only after quiet minutes: a firewall in between has forgotten the connection, and drops silently.
- **Do not simply raise the time.** Who needs 60 seconds should give a receipt, and work in the background.

## D. Uneven

| Sign | Cause | Repair |
|---|---|---|
| One server has twice the load | Sticky sessions, or a few large customers behind one address | Session out of the server |
| A new one gets almost nothing | Long connections (WebSocket, HTTP/2, gRPC) stay where they are | Limit the life of connections. For gRPC, balance each call, on layer 7 or in the client |
| One is slow, and gets the same share | Round robin does not look at it | Least connections, or take out the slowest |
| The fastest one gets everything | It gives errors, and errors are quick | The passive check must count errors |
| One data center has all | The names are remembered at a large provider | Another way to share between regions |

## E. Lost login or cart

The session is in the memory of one server. Each release, each restart, each change of address throws people out. For now: sticky by cookie, and not by address. Really: a shared store.

## F. Wrong address, redirects, cookies

| Sign | Cause |
|---|---|
| All visitors have the address of the balancer | The application does not read the header, or the web server does not trust the balancer |
| Endless redirect | The balancer speaks HTTPS outside and HTTP inside. The application sees HTTP, and sends to HTTPS. It must read `X-Forwarded-Proto` |
| Limits for each user hit everybody | They count the address of the balancer |
| Somebody passes the limits | He writes `X-Forwarded-For` himself. Count from the **right** end: only what your own balancer has added is true |

## G. Everything is down at once

- The certificate of the balancer. See `tls-certificates`.
- A new configuration reached all at the same time. Roll out in steps, also for configuration.
- **A wave after a short failure:** all clients come back in the same second, and repeat. The servers die again. Let in a part, then more. Clients need growing pauses with a random part.
- The protection in front blocks real people after a rule was changed.

## H. CDN

| Sign | Cause |
|---|---|
| A user sees the account of somebody else | A personal page was stored. **Emergency.** Delete the store, `Cache-Control: private, no-store`, and tell the people for security |
| Old content after a release | Long life without changing names. Names with a hash for files, short life for pages |
| Almost nothing is stored | Cookies or changing parameters in each address. Look at the answer header that tells hit or miss |
| The attack reaches the servers anyway | They can be reached directly. Allow only the CDN |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

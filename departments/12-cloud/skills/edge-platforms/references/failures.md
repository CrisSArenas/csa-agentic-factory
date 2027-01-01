# Edge platform failures: sign, cause, proof, repair

## A. The page is old

Ask each cache, from inside to outside:

| Place | See it | Empty it |
|---|---|---|
| Data cache of the framework | Log of the function: was it called at all? | `revalidateTag`, `revalidatePath` |
| Page cache (ISR) | `x-vercel-cache: HIT`, `STALE` | The same, or wait for the time |
| CDN | `cf-cache-status`, `age` | By address. Everything: only with a yes, because then all visitors come to the origin at once |
| Browser | DevTools, `(from disk cache)` | Cannot be emptied from outside. So never a long time for HTML |
| Service worker | DevTools, Application | A new version that removes itself |

`curl -sI ADDRESS | grep -iE 'cache|age|vary|etag'`

## B. Somebody sees things of somebody else

**An incident, and not a bug.** First switch the cache off for this route. Then empty it. Then `security-incident`: whose data, who saw it, since when?

Cause almost always: an answer with a login was stored for all. `Cache-Control: private, no-store` for everything with a session. Or a variable at the top of the file: the same copy serves several people, and remembers the first one.

## C. It is cut off

| Sign | Cause |
|---|---|
| `FUNCTION_INVOCATION_TIMEOUT`, 504 | Too long. What does it wait for? |
| Error 1102 at Cloudflare | Processor time. Pictures, encryption, large JSON |
| Error 1101 | Exception in the worker. `wrangler tail` |
| `FUNCTION_PAYLOAD_TOO_LARGE`, 413 | Files do not go through the function. Signed address, directly to the storage |
| Works locally, `Module not found` at the edge | The runtime does not have everything of Node. `nodejs_compat`, or the Node runtime |
| Mail after the answer does not come | The function was ended. `waitUntil`, `after`, or a queue |

## D. Slow

1. Only the first visit? Cold start: large package, much at the beginning.
2. From everywhere, or only from far away? Way to the database.
3. Questions one after the other? `Promise.all`, or one question with a join.
4. Region of the function: `x-vercel-id: syd1::iad1::...` means: visitor in Sydney, function in Washington.
5. Page is "for each visit", and does not need to be.

## E. Too many connections

`remaining connection slots`, `too many clients`. Each copy has its own pool. Address of the **pooler**, and not of the database. Prepared statements off, if the pooler works for each transaction. One client outside of the function, and not one for each call.

## F. Settings

| Sign | Cause |
|---|---|
| `undefined` in production | Only set for preview. Or changed, and not released again. Values for the browser are built in **while building** |
| A secret is in the browser | The prefix. Change the secret now |
| The preview changed real data | It had the variables of production |

## G. Domain

- Redirect loop: Cloudflare in front of Vercel, encryption "flexible". Set to strict. Or only DNS, without the proxy.
- Certificate is not made: CAA record, or the name does not lead there.
- `www` and without: one of them leads to the other, and **only** one direction.

## H. The bill

| Line | Usual cause |
|---|---|
| Traffic out | A large video or PDF, somebody has linked it. Robots for AI training |
| Function calls | A page asks each second. A robot. A loop: function calls itself |
| Pictures | Each size is counted. A robot asks for all |
| Logs | Everything is kept |

First: which route, which visitors (`user-agent`, country)? Then block at the entrance. Then make it static. And write to the support: they often help the first time.

## I. Going back did not help

The code is the old one, and the database is the new one. Or the cache is still full of the new one. So each change of the database is made in two steps: first add, release, and remove a week later.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

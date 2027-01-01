# Details that come up each time

## Codes (HTTP)

| | For |
|---|---|
| 200, 201, 204 | Good. Created. Good, without content |
| 202 | Accepted, and works on it |
| 400, 422 | Input is wrong. Say which field. One of both, for all |
| 401, 403 | Not logged in. Logged in, and may not |
| 404 | Not there, **or** belongs to somebody else |
| 409 | Does not fit to the state: already paid, changed by others |
| 429 | Too many. `Retry-After` |
| 500, 503 | Our fault. Not now |

4xx: repeating does not help, except for 429 and mostly 409. 5xx: repeating can help.

## Lists

By mark (cursor), and not by page number: with pages, things are missing or double if something is added meanwhile.

```
GET /v1/orders?limit=50&after=c_9f  ->  { "data": [...], "next": "c_a3" }     next: null at the end
```

Sorted in a fixed way, with the id as the last criterion. Highest limit 100 or so. Total number only if somebody needs it: it is dear.

## Changing a part

`PATCH` with only the fields that change. `null` = empty it. Missing = leave it. Two at the same time: `ETag` with `If-Match`, otherwise the later one covers the earlier one silently.

## Actions

Not everything is a thing. `POST /orders/ord_81/cancel` is clearer than `PATCH {"state":"cancelled"}`, if rules hang on it.

## Long work

```
POST /v1/exports -> 202 { "id": "exp_5", "state": "running" }
GET  /v1/exports/exp_5 -> { "state": "done", "url": "...", "expires_at": "..." }
```

Plus a webhook for those who do not want to ask.

## Webhooks

Signed, with a time in it (against playing it again). Sent again with growing pauses, for a day or more. Number of the event, because it may come twice. Little inside, mostly id and kind: the receiver asks for the rest. A page on which one sees what was sent, and can send it again. Addresses of customers: never into your own network.

## REST, GraphQL, gRPC, events?

| | For |
|---|---|
| REST | The normal case, outside, everybody can do it |
| GraphQL | One surface that needs much from many things. Limits for depth and price are a must |
| gRPC | Between own services, much and quick |
| Events | "This has happened", for others that want to know |

## A library

The same rules. In addition: few public names, sensible defaults, the simple thing with one call, errors as own types, nothing global, does not print anything by itself.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

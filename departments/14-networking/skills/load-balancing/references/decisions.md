# Load balancing decisions

## Which method?

| Method | For | Not for |
|---|---|---|
| Round robin | Equal servers, short equal requests | Requests of 10 ms and 30 s mixed |
| Least connections | Different or long requests | Very short ones. No difference there |
| Two random ones, the better wins | Many balancers that do not know each other | |
| Hash of a key | Caches, WebSocket rooms | Few large customers |
| Weights | Different machines, slow rollout of a new version | As a permanent answer to one slow server |

## Own software, device or cloud?

| | Service of the cloud | NGINX, HAProxy, Envoy |
|---|---|---|
| Operation | Almost none | Yours: updates, two of them, monitoring |
| Cost | By hour and traffic | Machines and people |
| Special rules | Limited | Everything |
| Take it | In the cloud, normally | Own data center, special needs |

Two levels are common: the service of the cloud outside, and a proxy near the application. But no third one without a reason. Each level has its own times and logs.

## Active and passive checks

| | Active: it asks by itself | Passive: it watches real answers |
|---|---|---|
| Finds | Dead ones, before a user comes | Those that answer the check, and fail for real requests |
| Blind for | Everything that the check does not ask | A server without traffic |

Use both. In the open version of NGINX there is only the passive one: after `max_fails` errors (default 1) within `fail_timeout` (default 10 s), the server pauses for the same time. Active checks need the commercial version, or another product.

## How many servers?

```
N = peak / (what one can do at 70%) , rounded up, plus 1
```

Example: 2,400 requests a second at the peak. One server does 500 until it gets slow. 2,400 / (500 x 0.7) = 6.9 -> 7, plus 1 = 8. With one down: 2,400 / 7 = 343, or 69%. Good.

In three zones, the loss of a **zone** must be carried: 9 servers, 3 in each. Without one zone: 2,400 / 6 = 400, or 80%. That is tight. So 12: 2,400 / 8 = 300, or 60%.

## Two regions

| Way | Switches in | Good for |
|---|---|---|
| DNS with health check | TTL, and longer, because some remember it | Simple, minutes are fine |
| Anycast, or a global balancer of the cloud | Seconds | Large public services |
| The client knows two addresses | At once | Apps that you write yourself |

The balancer is the easy part. The hard question is the **data**: may both regions write? See `disaster-recovery`. And calculate: with two active regions, each must be able to carry everything.

## Times, as a start

| Place | Wait for the answer | Keep quiet connections |
|---|---|---|
| CDN | 30 s | |
| Load balancer | 20 s | 60 s |
| Proxy | 15 s | 65 s |
| Application | 10 s | 75 s |
| Database query | 5 s | Pool with a maximum age |

They are a start, and no rule. The **order** is the rule. Defaults are often different: NGINX waits 60 s for an answer, and an Application Load Balancer in AWS closes quiet connections after 60 s.

Long things (reports, uploads, WebSocket) get their own address with their own times, and not a higher time for all.

## Repeats

| Request | Repeat? |
|---|---|
| Reading, and no connection was made | Yes, once, on another server |
| Reading, and the answer took too long | Carefully. It may still be running |
| Paying, sending, creating | Only with an id that prevents doubles |
| More than 10 to 20% of all requests are repeats | Stop all repeats (budget). The system is ill, and needs rest |

## Protection in front

- A limit for each customer or key, and not only for each address.
- Maximum size for body and header.
- Maximum time until the complete request has arrived. Otherwise, slow clients take all places.
- When overloaded: say no **quickly** (429 or 503 with `Retry-After`), instead of letting everybody wait.

## Checked

Checked on 2027-01-01: [NGINX upstream](https://nginx.org/en/docs/http/ngx_http_upstream_module.html), [NGINX proxy](https://nginx.org/en/docs/http/ngx_http_proxy_module.html), [HAProxy](https://docs.haproxy.org/3.2/configuration.html), [Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-load-balancer-attributes.html), [HTTP codes](https://www.rfc-editor.org/rfc/rfc9110).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

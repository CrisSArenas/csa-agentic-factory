# Web server decisions

## Which one?

| | Strong | Weak |
|---|---|---|
| Caddy | Certificates by itself, short configuration, safe defaults | Fewer people know it, modules need an own build |
| nginx | Very widespread, quick, little memory | Some traps in the configuration. Changing backends by API only in the paid version |
| Apache | `.htaccess`, many modules, old programs | More memory with the old model of processes |
| Traefik | Finds containers by itself | Many layers of settings |
| HAProxy | The best for spreading load | No files from the disk |
| Cloud (CDN, load balancer) | No server | Limits, price for traffic |

Do not change a working one because of a benchmark. The program behind it is nearly always 100 times slower.

## Cache: what, where, how long?

| Content | Header | Where |
|---|---|---|
| `app.4f2c1a.js` | `public, max-age=31536000, immutable` | Everywhere |
| HTML | `no-cache`: keep, but ask each time | Browser. CDN for some seconds, if it is the same for all |
| Prices, lists for all | `public, s-maxage=30, stale-while-revalidate=60` | CDN |
| Anything with a login | `private, no-store` | Nowhere |
| Errors | Some seconds | So that a storm does not reach the program |

**Before** you switch on a cache for everybody: what is in the key? If the language, the currency or the login is missing there, somebody sees the page of somebody else. Test with two users.

`proxy_cache_lock on`: when something has expired, only **one** request goes to the program, and not 800.

## Limits

| Place | A start | By |
|---|---|---|
| Login, password, code | 5 each minute | Address **and** account |
| Search, expensive pages | 2 each second, some more at once | Address or key |
| All others | 20 to 50 each second | Address |
| API | By contract | Key |

Behind one address, a whole company or mobile network can sit. So generous by address, and strict by account.

## TLS

Version 1.2 and 1.3, and nothing below. Take the settings of the Mozilla generator, "intermediate". HTTP/2 always. HTTP/3 through the CDN is easy. By yourself: UDP 443 must be open, and the processor works more.

## How many layers?

```
CDN -> load balancer -> nginx -> program
```

Each layer has times, limits, sizes, logs. Do you need each of them? In the cloud, nginx between load balancer and program is often left over from earlier. It makes sense for: static files, buffering slow visitors, several programs under one name.

Gunicorn, Puma, PHP-FPM **need** something in front that protects them from slow visitors. Go, Node and Java can stand directly behind a load balancer.

## TCP port or socket file?

On the same machine: a socket is a little quicker, and cannot be reached from outside. A port is easier to test. Both are fine.

## Where do headers for safety belong?

One place. At the edge, if all sites have the same. In the program, if the CSP needs a new number for each page. Never in both. Two CSP headers together are stricter than each one alone.

## Maintenance and failure

- An own page for 502, 503, 504: static, small, without things from the program, with a number for support.
- For planned work: 503 with `Retry-After`, so that search engines wait.
- `proxy_next_upstream`: try another one for GET, and **not** for orders and payments.

## Checked

Checked on 2027-01-01: [nginx as a proxy](https://nginx.org/en/docs/http/ngx_http_proxy_module.html), [limits](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html), [cache headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching), [TLS settings](https://ssl-config.mozilla.org/), [Caddy](https://caddyserver.com/docs/). The limits are starting points. Count first.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

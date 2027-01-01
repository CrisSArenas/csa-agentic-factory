# Web server failures: number, cause, proof, repair

First: **who** has answered? The proxy, the CDN in front, or the program? Look at the headers, and ask the program directly: `curl -v http://127.0.0.1:8080/...`.

## 502 Bad Gateway

The proxy asked, and got no sensible answer. The error log of the proxy has the sentence:

| Sentence | Cause | Repair |
|---|---|---|
| `connect() failed (111: Connection refused)` | The program does not run, or listens somewhere else | `ss -ltnp` |
| `connect() ... (13: Permission denied)` | SELinux, or the rights of the socket | `setsebool -P httpd_can_network_connect on`, with a yes |
| `upstream prematurely closed connection` | The program died, or has closed a connection that the proxy wanted to use again | Its log. Its keep-alive must be **longer** than that of the proxy |
| `upstream sent too big header` | Large cookies or tokens | First: why so large? Then `proxy_buffer_size 16k` |
| `no live upstreams` | All are marked as broken | `max_fails`. What was the **first** error? |
| `no resolver defined`, or old address | nginx asks for names only at the start | `resolver`, and the name in a variable, or reload after a change |

## 504 Gateway Timeout

The program runs, and does not answer in time. Do not simply raise the time. What does it wait for? Long work belongs into a queue, with an answer at once and a place to ask.

Exactly 60.0 seconds in the log is the default time of the proxy.

## 499 (only nginx)

The **visitor** has gone. Too slow for him, or a load balancer in front has less patience. Many of them are a 504 that nobody sees.

## 413, 414, 431

Body, address or headers too large. `client_max_body_size`, and the limit of the program too. 431: cookies.

## 403

| Cause | Prove |
|---|---|
| Rights: each folder on the way needs `x` for the user of the server | `namei -l /srv/www/shop/index.html` |
| No index file | |
| SELinux | `ausearch -m avc -ts recent`, `restorecon -Rv /srv/www` |
| A rule, or a WAF in front | Its log |

## 404, and the file exists

`root` adds the complete path, `alias` replaces the part of the location. `try_files` for programs with their own paths in the browser: `try_files $uri /index.html`. But not for `/api` and `/assets`, otherwise a missing script gets HTML with code 200.

Which location wins? Exact (`=`), then the longest beginning with `^~`, then the **first** matching pattern (`~`), then the longest beginning. `nginx -T` shows the complete configuration.

## Redirect loop

Outside is `https`, the proxy in front speaks `http` with you, and the program says: "please use https". Forever. Pass on `X-Forwarded-Proto`, and let the program trust it. At a CDN: encryption to the origin set to "strict", and not "flexible".

## Wrong site, or wrong certificate

No site fits the name, so the first one answers. Order, `default_server`, typing error in `server_name`. With IPv6: `listen [::]:443` forgotten.

## The address of the visitor is always the same

It is the one of the proxy in front. `real_ip`. And with it: limits by address count all visitors together, so they suddenly lock out everybody.

## Websockets and streams

| Sign | Repair |
|---|---|
| Answer 400 or 426 | `proxy_http_version 1.1`, headers `Upgrade` and `Connection` |
| Breaks after 60 s of silence | `proxy_read_timeout`, or a ping each 30 s |
| Text comes in one piece at the end | `proxy_buffering off` for this location, or `X-Accel-Buffering: no` from the program. Compression can hold it back too |

## Slow

1. `$request_time` against `$upstream_response_time`. If both are equal, the program is it. If only the first is large, the **line of the visitor** is slow.
2. Too few connections: `worker_connections are not enough`, or the limit for open files.
3. Apache with `prefork` and keep-alive: each waiting browser holds a process. Use `event`.

## Reload without effect

Error in the configuration: nginx keeps the old one, and says it only in the log. Old workers live on, as long as somebody is connected (`worker_shutdown_timeout`). Another file than you think: `nginx -T | head`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

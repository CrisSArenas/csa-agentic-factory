---
name: web-server
description: "Configures nginx, Apache and Caddy as web server and reverse proxy: virtual hosts, TLS, timeouts, caching, compression, headers, limits, logs and safe reloads. Use for 502, 504, 413, 499 or 403 errors, redirect loops, wrong client address behind a proxy, slow static files, security headers, websockets through a proxy, or when putting an application online."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Web server and reverse proxy

The web server is the doorman. It speaks with the whole world, and only sends on what makes sense. Most faults happen at the seam between it and the program behind: who waits how long, who knows the real address of the visitor, and who is allowed to cache what.

## When to use

- Putting a program or a website online
- Errors 502, 503, 504, 413, 499, 403, redirect loops
- TLS, headers, limits, cache, compression
- For several machines behind one address use `load-balancing`. For the certificate itself use `tls-certificates`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, testing (`nginx -t`, `apachectl configtest`, `caddy validate`) | Reload in production |
| `curl -v` to your own site | Restart. It cuts connections |
| | HSTS with a long time, and `preload`. Browsers remember it for a year |

Always: test, **then** reload, then look at the result. Keep the old configuration.

## Steps

### 1. Which one?

Caddy for small things with certificates by itself. nginx for most. Apache, if programs need `.htaccess` or its modules. In a cluster or cloud, often what is already there. See [decisions](references/decisions.md).

### 2. A file for each site

```nginx
server {
    listen 443 ssl;
    http2 on;
    server_name shop.example.com;
    ssl_certificate     /etc/letsencrypt/live/shop/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/shop/privkey.pem;

    client_max_body_size 10m;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $remote_addr;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_connect_timeout 3s;
        proxy_read_timeout 30s;
    }
}
```

And a **first** default site that refuses unknown names:

```nginx
server { listen 443 ssl default_server; ssl_reject_handshake on; }
```

### 3. Who is the visitor?

The program sees only the proxy. So pass on the address, and let the program trust this header **only** from the proxy. If another one stands in front (CDN, load balancer), say so: `set_real_ip_from` and `real_ip_header`. Writing `$remote_addr`, and not `$proxy_add_x_forwarded_for`, throws away what a visitor has invented.

### 4. Times

From outside to inside, each one shorter: browser > proxy > program > database. If the proxy gives up first, the program goes on working for nobody.

### 5. Limits

Size of the body, requests for each address (login strictly, the rest loosely), number of connections. Answer with 429. Count first (`limit_req_dry_run on`), then refuse.

### 6. Static files

Directly from the disk or a CDN, and not through the program. Names with a hash get a year and `immutable`. HTML gets `no-cache`. Compression for text, and not for pictures.

### 7. Headers

| Header | Value |
|---|---|
| `Strict-Transport-Security` | First `max-age=300`, then a week, then a year |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Content-Security-Policy` | First as `...-Report-Only`, for weeks |
| `Server` | Without a version |

In nginx: a single `add_header` in a deeper block removes **all** inherited ones. Write them into one file, and include it.

### 8. Logs

Time, status, size, duration in total, **duration of the program behind** (`$upstream_response_time`), a number for the request that is passed on. No tokens from addresses. Rotation.

### 9. Prove it

```
curl -sI https://shop.example.com           status, headers
curl -sI http://shop.example.com            301 to https, one step
curl -sk https://SERVER-IP                  refused
curl -s -o /dev/null -w '%{http_code} %{time_total}\n' ...
```

Plus: a file that is too large, the program stopped (own friendly page with 502 or 503), and during a reload a download that goes on.

## Done when

- The checks above have the expected results, and they run after each change
- The program knows the real address, and an invented header does not work
- A stopped program shows a decent page, and an alert
- The configuration is in git, and is tested in the pipeline

## Common mistakes

- `proxy_pass http://x/` with a slash at the end. It cuts the path. Without one, it does not.
- `if` inside of `location` in nginx. Mostly, it does something else than one thinks.
- `.git` and `.env` in the web folder.
- A 200 with the home page for everything that does not exist.
- Caching pages with a login.
- `root` inside of a location where `alias` is needed.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | You have a number: 502, 504, 413 ... |
| [references/decisions.md](references/decisions.md) | Which server, cache, limits, websockets, TLS |
| [references/example.md](references/example.md) | 502 only on some requests |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

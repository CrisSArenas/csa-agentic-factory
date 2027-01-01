---
name: load-balancing
description: "Designs and repairs load balancers, reverse proxies and CDNs: health checks, timeouts, sticky sessions, draining, TLS and failover between regions. Use for 502, 503 or 504 errors, uneven load, users who lose their session, errors during a release, NGINX, HAProxy, Envoy, ALB, NLB, Application Gateway or Cloudflare, or when one server must become several."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Load balancing

A load balancer hides broken servers from people. It can only do this if it **notices** that they are broken. So the health check is the most important line of the configuration, and the one that is thought about the least.

## When to use

- One server becomes several, or a second region is added
- 502, 503, 504, sometimes or always
- Uneven load, lost sessions, errors during each release
- A CDN or protection in front of a website
- Not if the way of the failure is unknown. Use `network-troubleshooting`. Not for the inside of Kubernetes. Use `kubernetes-troubleshooting`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Statistics, logs, states of the servers | Changing checks, timeouts, weights, certificates |
| Testing one server directly | Taking out a server. Can the others carry the load? |

Change one server, or one percent of the traffic, first. And know how to send everything back in a minute.

## Steps

### 1. Draw the chain with its times

```
client -> CDN -> load balancer -> proxy -> application -> database
```

Write at each arrow: how long does it wait for an answer, how long does it keep a quiet connection? Most riddles with 502 and 504 are visible on this line.

**Rule for waiting:** from outside to inside, each one waits a **little shorter**. Database 5 s, application 10 s, proxy 15 s, load balancer 20 s. Then the one who knows the reason reports the error.

**Rule for quiet connections:** from outside to inside, each one keeps them **longer**. The load balancer 60 s, the application behind it 75 s. Otherwise, the application closes at the moment when the balancer sends, and the user sees a 502.

### 2. Choose the layer

Layer 4 passes on connections: fast, any protocol, does not understand anything. Layer 7 understands HTTP: path, header, cookies, repeats, rules. Websites and APIs: layer 7. Databases, mail, games, very high load: layer 4.

### 3. Write a health check that tells the truth

- It asks a page of **this** application, which tests what only this server needs.
- It does **not** ask the shared database. Otherwise one slow database takes out all servers at once.
- Interval and number: 5 seconds, 3 failures. So a dead one is out after 15 seconds. Calculate it for yours.
- What happens when **all** are ill? Good balancers then send to all, instead of none. Know what yours does.

Add a passive check: look at the real answers, and take a server out if it gives many errors.

### 4. How to share the load

Round robin for equal and short requests. Least connections when they differ. By a key (hash) when the same customer should meet the same cache. See [decisions](references/decisions.md).

### 5. No memory in the server

Sessions belong into a shared store or a signed cookie. Sticky sessions are a bandage: the load gets uneven, and each release throws people out.

### 6. Leaving and entering

- **Out:** first "no new ones", then wait until the running ones are finished (draining, for example 30 to 300 s), then stop. The application must finish its work on the stop signal.
- **In:** only when the check is good. And slowly, because a cold server cannot take a full share (slow start).

### 7. Repeat carefully

Repeating on another server helps for reading. For paying and sending, it can do it twice. Only with an id that the application knows. And with a limit: otherwise, the repeats kill the rest when the system is already ill.

### 8. Pass on who is asking

`X-Forwarded-For`, `X-Forwarded-Proto`, or the PROXY protocol. The application believes them **only** from your own balancer. Anyone else can write them too. And nobody may reach the servers past the balancer.

### 9. Prove it

Under load: kill one server hard, stop one softly, make one slow (not dead), and release a new version. Count the errors that a client sees. The **slow** one is the hardest. Most setups fail there.

## Done when

- The chain with all times is written down, and the two rules fit
- The four tests of step 9 were done with numbers
- With one server less, the rest stays below 70% load
- Client addresses in the logs are the real ones, and cannot be faked

## Common mistakes

- The check asks for `/`, and the error page has code 200.
- Two servers with 80% load each. If one dies, the other gets 160%.
- The balancer itself exists only once.
- A higher timeout as the answer to 504. People wait longer, and the queue grows.
- Testing with one client and sticky sessions. Everything goes to one server.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | 502, 503, 504, uneven load, lost sessions |
| [references/decisions.md](references/decisions.md) | Method, regions, CDN, limits, own or from the cloud |
| [references/example.md](references/example.md) | Random 502 errors, one in two thousand |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

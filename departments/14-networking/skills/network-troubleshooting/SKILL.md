---
name: network-troubleshooting
description: "Finds where a connection breaks, layer by layer, and proves it from both ends. Use when something cannot connect, times out, is refused, is slow or works only sometimes: DNS, TCP ports, firewalls, VPN, MTU, routing, TLS certificates, proxies, load balancers, or when people say it's the network."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Network troubleshooting

A connection is a chain of small steps: name, route, port, encryption, request. Test them in order and the first broken one is your answer. Guessing is slow here, because every layer can look like every other one from the outside.

## When to use

- "Cannot connect", "times out", "connection refused", "certificate error"
- Slow or unstable connections
- It works from one place and not from another
- Not for designing a network. Use `network-design`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Name lookups, one connection to a port you are meant to use, reading routes and settings | Changing firewalls, routes, DNS or interface settings |
| `traceroute` and `ping` in small numbers | Capturing traffic. It can contain passwords and private data |
| Reading counters and logs | Scanning port ranges, or anything on networks you don't own |

**Never change a remote firewall, route or interface without an automatic way back.** One wrong line locks you out. See [decisions](references/decisions.md).

## Steps

### 1. Ask five questions

Most cases are half solved here.

1. **From where to where?** Exact source, name, address and port.
2. **What exactly happens?** Refused at once, a timeout, or an error after connecting? The exact text matters.
3. **Always or sometimes?** If sometimes, in what rhythm?
4. **Who can, and who cannot?** Find the smallest difference between the two.
5. **Since when, and what changed?** Certificates and passwords also end without anybody changing something.

### 2. Run the chain test from the place that fails

```
python scripts/netcheck.py https://api.example.com
python scripts/netcheck.py db.internal:5432
```

It tests name, port, encryption and answer for each address, and names the first broken step. It opens normal connections only, and changes nothing.

**Run it from the machine with the problem.** A test from your laptop tells you about your laptop. Then run it from a place that works, and compare.

### 3. Read the sign

| You see | What it proves | Look at |
|---|---|---|
| Name not found | Nothing was sent to the server yet | DNS |
| Different addresses in both places | They talk to different servers | DNS: split zones, old cache, hosts file |
| **Refused**, at once | The host was reached, and nothing accepts on this port. Or a firewall refuses actively | Service down, wrong port, listens only on `127.0.0.1` |
| **Timeout** | No answer came back | Firewall that drops, wrong route, host off, or the way **back** is broken |
| Connects, then hangs with larger data | Small packets pass, and large ones do not | MTU, often with VPN |
| Connects, then encryption fails | The network is fine | Certificate, name, versions, or a proxy in between |
| Connected, answer 502, 503 or 504 | You reached the proxy | The server behind it |
| IPv6 fails, IPv4 works | Browsers hide it, and programs hang | The IPv6 route or a wrong AAAA record |

Refused and timeout are the two most useful words in this work. Never report "cannot connect" without saying which one.

### 4. Cut the way in half

Test from a point in the middle: a jump host, the load balancer, the server itself.

```
client -> [firewall] -> load balancer -> [firewall] -> server
   X                          ?                          ok
```

On the server, test `127.0.0.1` first, then its own address, then from a neighbor, then from outside. The break is between the last that works and the first that fails.

### 5. Look from both ends

If you still don't know, look at the packets, with a yes from the owner. Capture at both ends at the same time, with a small filter and a limit:

```
tcpdump -ni any -c 200 'host 203.0.113.7 and port 443'
```

| Client sends | Server sees it | Server answers | Client sees it | The break |
|---|---|---|---|---|
| yes | no | | | On the way there |
| yes | yes | no | | On the server: its firewall, its route back, nobody listens |
| yes | yes | yes | no | On the way back |

This table ends most discussions between teams.

### 6. Write the cause, then repair

One sentence: *"The return route for 10.20.0.0/16 is missing on the core router, so answers to VPN users are dropped."* Show the exact change, the effect on others, and the way back. Wait for a yes.

### 7. Prove it

- The same test, from the same place that failed
- A test that must still be refused, so that you did not open too much
- For "sometimes": test for at least three times as long as the normal pause between two failures

## Done when

- You can name the step, the place and the cause, with output from both sides
- The test that failed now passes, and the forbidden one still fails
- The change is written in the system that manages the network, not only on the device

## Common mistakes

- Testing with `ping` only. Many networks block it, and many broken services answer it.
- Forgetting the way back. Many firewall and routing problems are there.
- Seeing stars or loss in the middle of a `traceroute`, and stopping there. If later steps are fine, that router only answers slowly.
- Opening the firewall "for a test", and leaving it open.
- Switching off certificate checks to make the error go away.
- Changing two things at once.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | You know the sign, and want cause, proof and repair |
| [references/commands.md](references/commands.md) | You need the right command for Linux, Windows or Mac |
| [references/decisions.md](references/decisions.md) | You must choose a repair, or change something remote |
| [references/example.md](references/example.md) | You want to see a complete case |
| `scripts/netcheck.py` | First test from any machine with Python |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

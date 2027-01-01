# Routing decisions

## Static, OSPF or BGP?

| Situation | Choice | Why |
|---|---|---|
| A branch with one exit | Static default route | Nothing to learn |
| A branch with two exits | Static with a test of the far side, or dynamic routing over both tunnels | A static route alone does not notice that the far side is dead |
| Several routers in one company, with several ways | OSPF, one area (up to some dozen routers) | Finds the way by itself, and recovers in about a second |
| The maker recommends IS-IS, and the team knows it | IS-IS | Just as good |
| Internet providers, partners, clouds | BGP | Made for neighbors that do not trust each other. With filters |
| Data center with leaf and spine | BGP, also inside | One protocol, and clear rules |

One protocol for each job. Between two protocols there is one place, with a filter and a mark for the routes.

## How does a router choose?

1. The **most exact** route, always. A /24 beats a /16, whatever the protocol.
2. With equal length: the more trusted source. Typical values on many devices: connected 0, static 1, BGP from outside 20, OSPF 110, BGP from inside 200. They differ between makers.
3. Inside one protocol: the best value of this protocol.

Use rule 1 on purpose: to keep a way as a reserve, announce the **shorter** route there and the exact ones on the main way. And watch it as a danger: somebody who announces a more exact route takes your traffic.

## How do I influence BGP?

| Goal | Tool | Works |
|---|---|---|
| Which way do **we** take out? | Local preference: higher wins | Inside your network, for sure |
| Which way do **others** take to us? | 1. More exact routes on the wanted way | Almost always. But fill the table of the world as little as possible |
| | 2. Make the other way look longer: your number several times | Often. A provider can ignore it |
| | 3. Communities of the provider | Best, if they offer it. Read their page |
| Two lines to the **same** provider | MED, if they accept it | Ask them |

Main and reserve, in short: on the main way local preference 200 and normal announcements. On the reserve 100 and a longer path.

## Filters for a neighbor outside

| Direction | Rule |
|---|---|
| In | Not your own ranges. Not private and special ones. Nothing smaller than /24 (IPv4) or /48 (IPv6). If you need only the default route, accept only this |
| In | Routes that are **invalid** by RPKI: refuse. Unknown ones: accept |
| In | A maximum number. If it is passed, warn, then close. Set it some way above the normal number |
| Out | A list with your own ranges. Nothing else |
| Both | No route of provider A to provider B. Otherwise, you become their bridge |

And publish RPKI records (ROA) for your own ranges, with the exact length you announce. A wrong length makes your own routes invalid.

## Cloud connections

| Question | Good to know |
|---|---|
| Private line and VPN together | The clouds prefer the private line, if both announce the **same** routes. A more exact route on the VPN wins against it |
| How many routes may I send? | There is a limit, and for some connections it is small (100 is common). Passing it can close the session. Summarize |
| From one cloud network through a second one to a third? | Usually not. Use a hub |
| Way back | The route tables of the **subnets** need the route too, and not only the gateway |
| Is it encrypted? | A private line is private, but not encrypted by itself |

## How quickly does it notice a broken neighbor?

| Way | Time, roughly |
|---|---|
| The cable is dead, and the port goes down | At once |
| OSPF with default times | 40 seconds |
| BGP with the common times | 90 to 180 seconds |
| BFD | Below one second |

Switch on BFD for important links where something in between can hide a dead line. But not on slow radio links. There, it will cause false alarms.

## Checked

Checked on 2027-01-01: [BGP](https://www.rfc-editor.org/rfc/rfc4271), [no routes without a rule](https://www.rfc-editor.org/rfc/rfc8212), [safe operation of BGP](https://www.rfc-editor.org/rfc/rfc7454), [validation with RPKI](https://www.rfc-editor.org/rfc/rfc6811). Times and trust values are common defaults. Look at your device.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

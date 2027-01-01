# Rules for network work

## Who does what

| Need | Agent |
|---|---|
| Which layer, which order, who decides | `network-lead` |
| New sites, zones, redundancy, addresses | `network-architect` |
| Routes, neighbors, switches, loops | `routing-switching-specialist` |
| Rules and ports | `firewall-specialist` |
| Names, mail records, certificates | `dns-specialist` |
| Tunnels, remote and supplier access | `vpn-zero-trust-specialist` |
| Load balancers, proxies, CDN | `load-balancer-specialist` |
| Backups, rules for many devices, waves | `network-automation-specialist` |

## Normal order

Facts -> first broken step -> cause in one sentence -> change, simulated or read by a second person -> timer and second way in -> owner says yes -> one change -> two tests -> numbers before and after -> git

## Rules that are never skipped

1. No change on a remote device without an automatic way back.
2. Save the state before you change it: configuration, routes, neighbors, errors.
3. One change at a time.
4. Always two tests: what must work, and what must be refused. With a **new** connection.
5. Look at both directions.
6. IPv6 is part of every test.
7. Say "refused" or "timeout", and never only "does not work".
8. Each temporary rule or route has an end date.
9. Never open administration or databases to the internet.
10. Captures and configurations contain secrets. Store them safely, and never in a public place.
11. Scan only networks that the owner owns.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

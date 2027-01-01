---
name: routing
description: "Designs, changes and repairs static routes, OSPF and BGP between sites, clouds and internet providers, with filters and a safe way to change them. Use when traffic takes the wrong way or only works in one direction, when a neighbor does not come up or flaps, when adding a second provider, a cloud connection or a VPN with dynamic routes, or when someone asks static, OSPF or BGP."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Routing

Each router decides alone, for each packet, with one rule: the **most exact** route wins. Most mysteries end there. The other half end with the way **back**, which nobody had looked at.

## When to use

- Traffic goes the wrong way, or only in one direction
- OSPF or BGP neighbors do not come up, or come and go
- A second provider, a private line to the cloud, or a new site
- Before any change of routes on a device that is far away
- Not for switches, VLANs and loops. Use `switching`. Not when the layer is unknown. Use `network-troubleshooting`

## Safety first

| Free to do | Needs a yes, a time window and an automatic way back |
|---|---|
| Showing routes, neighbors and counters, `traceroute` | Any change of routes, filters, costs or neighbors |
| Simulating a change offline | Restarting a neighbor or a routing process. A hard reset drops all its routes |

**A routing change can cut off the device you are typing on.** Use a confirmed commit, a delayed reload, or a second way in. See `network-troubleshooting`, decisions.

**Never connect to a BGP neighbor outside without filters in both directions.** One missing filter can send the traffic of others through your line, and has made headlines more than once.

## Steps

### 1. Write the wish as a table

| From | To | Should go over | If that is down | Way back |
|---|---|---|---|---|
| HQ 10.64.0.0/20 | AWS 10.32.0.0/14 | Private line | VPN | The same |

The last column is the one that is always missing. Firewalls need the same way in both directions.

### 2. Look at what is true now

On **both** ends, for one real address:

1. Which route is used, and how exact is it? (`show ip route ADDRESS`, `ip route get ADDRESS`)
2. Where does it come from: connected, static, OSPF, BGP?
3. Which others lost, and why?

### 3. Choose the smallest tool

Static for a place with one exit. OSPF inside one company with several ways. BGP between two that do not trust each other, and for the cloud. See [decisions](references/decisions.md).

### 4. Write the filter first

Before a neighbor comes up:

- **In:** only what this neighbor may tell you, and a maximum number of routes
- **Out:** only your own ranges, as a list, and never "everything I know"
- Never accept or send: the default route by accident, private ranges on the internet, your own ranges from outside

By the standard, a BGP router should accept and send **nothing** to outside neighbors until a rule exists. Not all devices do this by default. So check it.

### 5. Simulate

Small change: read the next state line by line with a colleague. Larger: a lab with virtual devices, or an offline analysis of the configurations (Batfish can answer "which way would this packet take after the change?").

### 6. Change

1. Save the state: routes, number per neighbor, neighbors, traffic on the links.
2. Set the timer that goes back.
3. One change.
4. Compare the **number** of routes per neighbor. From 412 to 3 is an alarm, also when everything is green.
5. Test the table from step 1, in both directions, with a **new** connection.
6. Confirm.

### 7. Test the failure

Switch off the main way on purpose. How long? Does the traffic come back to the good way after that, and do you want this in the middle of the day?

## Done when

- The table is tested in both directions, with the main way on and off
- Filters and limits exist for every neighbor outside
- Each static route has a comment: why, who, until when
- The state before and after is stored with the change

## Common mistakes

- Repairing the way there, when the way back is broken.
- Redistribution from OSPF into BGP and back again, without marks. Routes then run in a circle.
- A static route to an interface that is always "up", so it is never withdrawn.
- Changing the costs of OSPF during the day. All routers calculate again, and sessions through firewalls break.
- Two default routes with the same value, and a provider that drops packets with the "wrong" sender.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Protocol, influence on the way, filters, cloud |
| [references/failures.md](references/failures.md) | Neighbor down, wrong way, flapping |
| [references/example.md](references/example.md) | A cloud connection that silently used the slow way |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

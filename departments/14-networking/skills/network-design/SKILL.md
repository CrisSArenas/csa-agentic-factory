---
name: network-design
description: "Designs office, data center, branch and cloud networks that stay simple, survive a broken part and keep attackers in one room. Use when planning a new site, a new segment, a hybrid or multi-cloud connection, redundancy, VLANs and zones, or when an existing network has grown without a plan and nobody has a diagram."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Network design

A good network is boring. Everybody can draw it from memory, one broken part is noticed by the monitoring and not by the users, and a stolen laptop reaches almost nothing. You get there with few building blocks that repeat, and not with clever exceptions.

## When to use

- A new office, data center, branch or cloud landing zone
- The network has grown, and nobody knows what depends on what
- New needs: voice, cameras, factories, guests, partners, remote work
- Two companies or two clouds must be connected
- Not for a connection that is broken now. Use `network-troubleshooting`. Not for the addresses alone. Use `ip-planning`

## Safety first

Designing is free. Everything that touches a device needs a yes, a time window and a way back. On paper, mark each step that could cut off the people who carry it out.

## Steps

### 1. Ask for needs, not for devices

| Question | Why it changes the design |
|---|---|
| Who and what must talk to whom? | Zones and rules |
| What does one hour without network cost, for each site? | How much redundancy is worth paying for |
| How much traffic, now and in three years, at the busiest hour? | Links and devices |
| What cannot stand delay or loss? Voice, video, control of machines | Priorities, and the path |
| What is old and cannot be protected? Cameras, printers, machines | Its own closed zone |
| Who runs it, how many people, which knowledge? | The simplest design they can repair at 3 in the morning |
| Which laws and contracts? | Cards, patients, critical infrastructure |

"Redundant everything" is not a need. Ask for the price of one hour.

### 2. Cut it into zones

A zone is a group of things with the same trust and the same rules. Start with these, and add only with a reason:

`users`, `servers`, `data`, `management`, `guests`, `machines and cameras`, `reachable from outside`

Between zones: a firewall, closed by default. Inside a zone: as little talking as possible. Laptops almost never need to reach each other.

**Management is its own zone.** The network devices, hypervisors and storage answer only from there.

### 3. Draw the flows

A table: from zone, to zone, service, direction, owner. 20 lines for a small company, 200 for a large one. This table **is** the design. The cables follow from it. It also becomes the firewall rules. See `firewall-rules`.

### 4. Choose the shape

See [decisions](references/decisions.md). In short: small sites get one firewall pair and some switches, without routing between them. Data centers get leaf and spine. Everything between gets a routed core with switches below.

Keep layer 2 small. A loop or a broken card should never be able to stop more than one floor or one rack.

### 5. Plan for a broken part

For each link and device ask: what happens when it dies, how long does it take, and who notices? Then look for **hidden single points**: both links in the same duct, both devices on the same power, both DNS servers on the same host.

Redundancy that nobody tests is a second part that is already broken. Put the test into the calendar.

### 6. Write names, addresses and standards

One scheme for names, addresses (`ip-planning`), VLAN numbers, descriptions of ports, time and logs. A site is a copy of a template, and not a piece of art.

### 7. Draw three pictures

- Where the cables go, with port and panel
- How traffic is routed, with addresses
- The zones, with the flows

Each fits on one page, has a date, and is stored beside the configuration in git. If a picture needs two pages, the design is too complicated.

### 8. Test before you build all of it

One site or one rack first. Then pull plugs, in front of a witness: one link, one power cord, one device, one provider. Write down how many seconds the users felt it.

### 9. Plan the move

Old and new side by side, one zone after the other, each with a way back. Move the hardest thing early, and not at the end.

## Done when

- The table of flows is signed by the owners of the zones
- Each single part that may fail was switched off once, with the measured time
- Three pictures exist, and a person who was not involved can explain them
- The configuration, and a way to restore it, is in git

## Common mistakes

- One large flat network, "because it is simple". It is simple for an attacker too.
- 60 VLANs, and a rule "any to any" between them. That is a flat network with extra work.
- Two providers, and both use the same cable in the street.
- Copying the design of a large company for 40 people.
- No way in when the network itself is down. Have a console over another path.
- Stretching layer 2 between sites. One loop then stops both.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Shape, redundancy, links, cloud, wireless |
| [references/failures.md](references/failures.md) | An existing design behaves strangely, or for a review |
| [references/example.md](references/example.md) | You want to see a complete small design |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

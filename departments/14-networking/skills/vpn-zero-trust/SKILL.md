---
name: vpn-zero-trust
description: "Plans and repairs secure access for people, sites and services with IPsec, WireGuard, client VPN or access by identity (zero trust, ZTNA). Use when remote staff or suppliers need access, a tunnel does not come up or drops, VPN is slow, split tunnel is in question, sites or clouds must be connected, or when someone wants to replace the VPN with zero trust."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# VPN and zero trust

A VPN answers "is this person allowed into the network?" once, in the morning. Zero trust asks "may this person, on this device, open **this** service, now?" each time. Most companies need both for a while: tunnels between places, and access by identity for people.

## When to use

- Remote work, suppliers, administrators
- Tunnel between sites, or to a cloud
- A tunnel does not come up, drops, or is slow
- The plan to get away from "once inside, everything is open"
- Not for the routes inside the tunnel. Use `routing`. Not for the zones. Use `network-design`

## Safety first

| Free to do | Needs a yes and a second way in |
|---|---|
| Reading states, counters, logs | Changing a tunnel through which **you** are connected |
| | Publishing a service, new accounts for suppliers |

Keys and shared secrets are never in a mail, a ticket or a screenshot of the configuration. And the VPN device itself is the most attacked machine of the company: updates for it come first, before everything else.

## Which way?

| Who | Choose |
|---|---|
| Staff, and some web applications | Access by identity in front of each application. No network access at all |
| Staff with many old programs | Client VPN, with rights by group, and then app by app to the first row |
| Administrators | Access by identity with a time limit, through one recorded place. Nobody has it permanently |
| Suppliers | One service, one person, one end date. Never a tunnel to the network |
| Site to site | IPsec (works with every maker), or WireGuard if both sides belong to you |
| Service to service in clouds | Private endpoints, or mutual TLS. Often no tunnel is needed |

## Steps

For a tunnel, take these six. For the way to access by identity, see the next part.

### 1. Write one sheet, for both sides

Addresses of the ends, networks behind them (do they overlap? `ip-planning`), IKEv2, encryption, lifetimes, who starts, key or certificate, times of contact. Both sides fill in the **same** sheet. Nine of ten tunnels that do not come up have a different value somewhere.

### 2. Choose modern settings

IKEv2, AES-GCM, a strong group of keys, certificates instead of a shared word if possible. Is a shared word needed? 32 random characters, a different one for each tunnel. IKEv1, 3DES and SHA-1 are over.

### 3. Build it with routes

A tunnel with an interface and routes (route-based) is easier to understand than one with lists of networks (policy-based). Two tunnels on two devices, with a test of the far side.

### 4. Set the packet size

Each tunnel takes some bytes. Set the MTU, and limit the TCP segments (MSS) at the tunnel. Otherwise "login works, large pages hang".

### 5. Firewall **inside** the tunnel

A tunnel is a cable, and not a permission. Only the flows from the table.

### 6. Prove it

Up in both directions, a large file, one side restarted, the keys renewed (wait for one lifetime), and a target that must be refused.

## The way towards zero trust

1. **One place for accounts,** with a second factor that cannot be tricked by a false page (passkeys, security keys).
2. **List the applications:** who uses them, from where, how important.
3. **Know the devices:** managed, encrypted, updated. An unknown device gets less.
4. **Move the first application,** an easy one with many users. Then the most dangerous one: administration.
5. **Write rules by group and device,** and not by address. Everything else is refused.
6. **Close the old way** for each application that was moved. Otherwise you have built a second door, and left the first one open.
7. **Look at the logs:** who was refused, and why? Repeat.

It takes years, and not a weekend. And it is not a product, although everybody sells one.

## Done when

- Each tunnel has a sheet, an owner, an alarm and a test of the reserve
- A supplier can open exactly one thing, and his access ends by itself
- A person who leaves has lost **all** access within an hour. This was tested
- For each moved application, the old way is closed

## Common mistakes

- Everyone gets the complete network after the login.
- The second factor for mail, and none for the VPN.
- One shared account for a supplier with 30 people.
- All traffic of remote staff goes through headquarters, also video meetings.
- "Zero trust" bought, and the old VPN is still open beside it.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | The tunnel does not come up, drops or is slow |
| [references/decisions.md](references/decisions.md) | IPsec or WireGuard, split tunnel, suppliers, order of the change |
| [references/example.md](references/example.md) | From VPN for everybody to access by application |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

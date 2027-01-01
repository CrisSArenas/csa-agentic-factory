# Decisions for access

## IPsec or WireGuard?

| | IPsec with IKEv2 | WireGuard |
|---|---|---|
| Works with | Almost every firewall and cloud | Linux, Windows, Mac, phones, some firewalls |
| Settings | Many, and both sides must be equal | Almost none. That is its strength |
| Login of people | With certificates, accounts, second factor | Only keys. Accounts need a product around it |
| Changing keys | Built in | The session, yes. The identity, by hand |
| Official requirements, such as FIPS | Possible | Mostly not |
| Take it for | Partners, clouds, different makers | Your own servers and sites |

## Everything through the tunnel, or only a part?

| | Everything (full) | Only inner networks (split) |
|---|---|---|
| Good | One place to filter and log | Fast. Video and cloud go directly |
| Bad | Slow. Headquarters becomes the narrow point | The laptop is in the internet and in the company at the same time |
| Needs | A large line | Good protection **on** the laptop |
| Take it | For machines with very high needs | For most staff today |

A middle way: split, and the names are still asked through your own DNS with filter.

## VPN or access by identity?

| Question | VPN | Access by identity |
|---|---|---|
| What does a stolen laptop reach? | Everything that the rules of the network allow | One application, until the next check |
| Old programs with strange ports | Yes | Depends. Needs an agent, or it does not work |
| How many changes for the user? | He must connect | He opens the address |
| The address of the server | Reachable for all VPN users | Invisible |
| Cost | The device, and its updates | For each person and month |
| If the service is down | Your own device | Nobody works. Plan an emergency way |

Honest order: first the second factor, then rights by group **in the existing VPN**, then the first applications by identity. The first two bring the most for the least money.

## Suppliers

| Bad | Good |
|---|---|
| A tunnel into the network of the supplier | A page that shows exactly one machine, in the browser |
| One account for the company | One for each person, with a second factor |
| Permanent | Opened for 4 hours, by a person here, with a ticket |
| "They know what they do" | Recorded, and somebody looks at a sample |
| Ends when somebody thinks of it | Ends by itself after 90 days |

Many large break-ins began at a supplier. It is the best place to start.

## Administrators

- Two accounts: one for mail, and one for administration.
- No permanent rights. They are given for some hours, with a reason.
- The way leads through one place that records. From a clean device, and not from the laptop with the mail.
- One emergency account, in an envelope, without the normal login system. Each use sends an alarm. Test it twice a year.

## How many tunnels?

Two for each important connection, on different devices, and best over different providers. Both up. Dynamic routes, so that they switch by themselves. An alarm as soon as **one** is down. Otherwise you find out when the second one fails.

Calculate the connections: n sites, each with each, need n x (n - 1) / 2. 12 sites need 66. So from some sites on: one or two hubs, or a product that builds them on demand (SD-WAN).

## Rights by what?

Rules with: group of the person, state of the device, sensitivity of the application, place and time as a **sign** and not as proof. Not with: the address. An address says only where somebody is, and not who.

## Checked

Checked on 2027-01-01: [IKEv2](https://www.rfc-editor.org/rfc/rfc7296), [WireGuard](https://www.wireguard.com/quickstart/), [zero trust architecture, NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final). Packet sizes are common starting values. Measure your own.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

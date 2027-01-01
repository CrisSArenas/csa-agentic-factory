# DNS decisions

## Which record?

| I want | Record | Careful |
|---|---|---|
| A name for an address | A, and AAAA for IPv6 | AAAA only if the service really answers over IPv6 |
| A name for another name | CNAME | Nothing else may stand at this name |
| The top of the domain to a cloud service | ALIAS or ANAME of the provider, or an HTTPS record beside an A record | Not in every DNS service |
| Mail | MX, to a **name** with an A record | Never to a CNAME, never to an address |
| Who may create certificates | CAA | Include everybody who does: CDN, cloud. Otherwise, the renewal fails |
| Proof for a service | TXT | Write into git what it is for. Delete it when the service is gone |
| Port and host of a service | SRV, or HTTPS/SVCB | |

## Which TTL?

| Kind | TTL |
|---|---|
| Normal records | 3,600 (one hour) |
| Before a move | 300 |
| Things that switch over by themselves (two sites) | 60 |
| Name servers, mail | 86,400 is fine. But lower it before a move |

A very short one for everything makes each visit slower, and when your DNS provider is down, you are gone at once. Some resolvers ignore very short ones.

## Inside and outside: one zone or two?

| Way | For | Against |
|---|---|---|
| **A separate name for inside:** `corp.example.com`, only on inner servers | Clear, no doubled records | Inner services have other names |
| The same name with different answers (split DNS) | One address for the user | Each change twice. With VPN, a riddle each week |
| Inner names in the public DNS, with private addresses | Works everywhere, and certificates are easy | Shows the structure. Some resolvers refuse private answers |

Take a domain that really **belongs** to you. Not `.local` (it is used for something else), and nothing invented such as `.corp`. For a private place without a real domain, `.internal` is reserved.

Cloud: connect the private zones with inner servers through forwarding rules in **both** directions. Draw it. This picture saves hours.

## DNSSEC: yes or no?

It protects against false answers. It also adds a new way to lose the complete domain.

| Yes | Rather not yet |
|---|---|
| The provider makes keys and renewal by itself | You would have to change keys by hand |
| Banks, authorities, protected mail (DANE) | Nobody would notice `SERVFAIL` at night |

Switching off or moving: first delete the DS record at the registrar, wait for its TTL, and only then the rest. In the wrong order, everybody with a checking resolver sees nothing.

## How many DNS providers?

One good one is enough for most. Two protect you if one is down completely. But then both must have the same records, and special functions (ALIAS, answers by region) do not fit together. Only with zones as code.

## Resolvers in the company

- Two at least, on separate hosts, and near the users.
- Only for your own networks. An open resolver is used to attack others.
- Block known bad names there. It is cheap, and works for all devices.
- Switch on logs. Who asked for what is the best trace after an attack. But it is also personal data: store it briefly, and decide who may look.
- Browsers can ask an outside service directly (DNS over HTTPS). Decide by policy.

## Mail, step by step

| Step | DMARC | When |
|---|---|---|
| 1 | `p=none; rua=mailto:...` | At once |
| 2 | Find all senders in the reports: newsletter, shop, accounting, ticket system | 2 to 6 weeks |
| 3 | Each one gets DKIM with your domain | |
| 4 | `p=quarantine` | When all real senders pass |
| 5 | `p=reject` | After some more weeks |

Passing needs SPF **or** DKIM, for the **same** domain as in the sender's address. Forwarding breaks SPF. That is why DKIM is the important one.

## Checked

Checked on 2027-01-01: [negative answers](https://www.rfc-editor.org/rfc/rfc2308), [CAA](https://www.rfc-editor.org/rfc/rfc8659), [SPF](https://www.rfc-editor.org/rfc/rfc7208), [DMARC](https://www.rfc-editor.org/rfc/rfc9989) (new standard of May 2026), [DNSSEC](https://www.rfc-editor.org/rfc/rfc9364), [HTTPS and SVCB records](https://www.rfc-editor.org/rfc/rfc9460). The TTL values are common practice.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

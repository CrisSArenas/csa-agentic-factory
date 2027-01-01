---
name: dns
description: "Designs, moves, secures and repairs DNS zones, records and resolvers, including mail records and split DNS. Use when a name does not resolve or gives an old address, before moving a domain or DNS provider, for NXDOMAIN, SERVFAIL, TTL, CNAME, MX, SPF, DKIM, DMARC, CAA or DNSSEC, or when mail from your domain lands in spam."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# DNS

DNS is a very old and very good system with one trap: everybody remembers the answers for a while, and nobody tells you how long. So a mistake lasts longer than its repair. Plan changes two days ahead, and keep the old thing alive until the last memory is gone.

## When to use

- A name does not resolve, or resolves differently in different places
- Moving a website, a mail system, a domain or the DNS provider
- New zones, internal names, names in the cloud
- Mail of your domain is refused or lands in spam
- Protection: who may change records, forgotten records, DNSSEC
- If you don't know yet that it is DNS, begin with `network-troubleshooting`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Looking up, comparing servers, exporting the zone | Any change in a public zone |
| | Changing the **name servers** or DNSSEC of a domain. A mistake there takes the complete domain away, with mail, for hours or days |
| | Deleting a record that "nobody needs" |

Save the complete zone before each change. The login at the registrar is the key to the whole company: second factor, two people, and an address for mail that does **not** lie in this domain.

## Steps

### 1. Who is responsible?

```
dig NS example.com +short
dig +trace www.example.com
```

Three places can be wrong: the registrar (which name servers?), the name servers (which records?), the resolvers (what do they remember?). Compare them in this order.

### 2. Ask the source and the memory separately

```
dig www.example.com @NAME-SERVER-OF-THE-ZONE     the truth
dig www.example.com @1.1.1.1                     what the world remembers
dig www.example.com                              what you remember
```

Is the truth right, and the others not? Then you can only wait for the rest of the TTL. It is the number in the second column, and it counts down.

### 3. Choose records on purpose

See [decisions](references/decisions.md). Two rules that prevent most mistakes:

- A name with a CNAME can have **no** other record. So never at the top of the zone, where the NS and MX records live. Use the ALIAS of your provider there.
- Point names to **names** of cloud services, and not to their addresses. These change.

### 4. Plan a move

| When | What |
|---|---|
| 2 days before | TTL from 86,400 to 300. Then wait at least the **old** TTL |
| Before | The new target works already. Test it with `curl --resolve` |
| The change | Only the one record. Write down the time |
| After | Ask several resolvers. Look at the log of the **old** target: who still comes? |
| For 48 hours | The old target stays alive |
| Then | TTL back to normal (3,600), old target off |

Somebody who asked yesterday, with a TTL of 24 hours, comes to the old address until this evening. And "does not exist" is remembered too. So create new records **before** you tell anyone.

### 5. Mail: three records, and then a policy

- **SPF:** who may send. One record only, with at most 10 lookups.
- **DKIM:** a signature for each system that sends.
- **DMARC:** what receivers do with the rest, and where they report it. Begin with `p=none` and read the reports for some weeks. Then `quarantine`, then `reject`.

Domains that never send mail: say so. SPF `v=spf1 -all`, and DMARC `p=reject`.

### 6. Clean up what is forgotten

A name that points to a cloud service you no longer have can be taken over: a stranger creates the service again, and owns `old.example.com`. So first delete the **name**, then the service. And go through all CNAMEs twice a year.

### 7. Write it as code

Zones in git, with review and a check (octoDNS, DNSControl, Terraform). Then there is a history, and a way back in one minute.

## Done when

- The servers of the zone, two public resolvers and the affected place say the same
- The old target gets no more questions, and is off
- Mail: a test message passes SPF, DKIM **and** DMARC
- The zone is stored, and two people have access to the registrar

## Common mistakes

- Lowering the TTL at the moment of the change. Too late: the old one still counts.
- Testing in the browser. It has its own memory.
- Moving DNS to a new provider, and forgetting records that nobody remembers: `_dmarc`, DKIM, records for checks, subdomains.
- Changing name servers while DNSSEC is on, without its steps. Result: `SERVFAIL` everywhere.
- A second SPF record. Then both are invalid.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Error codes, old answers, mail, takeover |
| [references/decisions.md](references/decisions.md) | Records, TTL, split DNS, DNSSEC, resolvers |
| [references/example.md](references/example.md) | Moving a domain with website and mail |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

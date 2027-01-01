# DNS failures: sign, cause, proof, repair

## A. Old or different answers

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| Changed two hours ago, and some still come to the old one | The TTL before the change | Ask the resolver twice. The number goes down | Wait. Keep the old target alive |
| Right everywhere, and wrong on one computer | Hosts file, the memory of the system or the browser | `Resolve-DnsName NAME -DnsOnly`, and the hosts file | Delete the line, clear the cache |
| Inside another one than outside | Split DNS | Ask the inner and a public server | Is it wanted? Then correct the forgotten side |
| One of two name servers has the old one | The second did not get the change | `dig SOA example.com @each-server`. The serial numbers must be the same | Transfer between both, or the number was not raised |
| After creating it: "does not exist" | Somebody asked before. "No" is remembered too | The SOA record shows for how long | Wait |

## B. `SERVFAIL`

```
dig example.com            SERVFAIL
dig +cd example.com        an answer comes
```

If the second one works, it is DNSSEC: signature expired, or the DS record at the registrar does not fit the key. Repair it at the provider. If nobody can: delete the DS record, and wait for its TTL.

If both fail: the servers of the zone do not answer, or the registrar points to servers that don't know the zone.

## C. The complete domain is gone

Look in this order:

1. **Is it still registered?** `whois`. An expired domain is the most common and most embarrassing cause. Was the reminder sent to somebody who has left?
2. Were the name servers changed at the registrar? By whom?
3. Do the servers answer, and do they know the zone?
4. DNSSEC, see B.

Did a stranger change it? Call the registrar, save all logs, and tell the people for security. During that time, he could have created certificates and read mail.

## D. Mail

| Sign | Cause | Repair |
|---|---|---|
| Nobody can write to you | MX is missing, points to a CNAME, or to a server that is gone | MX to a name with an address |
| Your mail lands in spam | DKIM or DMARC fails | Look into the header of a received test mail: `Authentication-Results` |
| SPF `permerror` | More than 10 lookups, or two SPF records | One record. Remove old senders. Large senders with their own subdomain |
| Only the newsletter fails | It signs with its own domain | DKIM with **your** domain in its settings |
| Forwarded mail is refused | SPF breaks when forwarding | DKIM must be right |
| Someone sends invoices in your name | No DMARC, or `p=none` | The way to `p=reject` in [decisions](decisions.md) |

## E. Certificates

- The renewal fails, `CAA record prevents issuance`: a CAA record, perhaps one level higher, does not name this authority.
- The check through DNS fails: the TXT record is at the wrong name, often doubled: `_acme-challenge.example.com.example.com`. Many web pages of providers add the domain by themselves.

## F. Slow names

| Sign | Cause |
|---|---|
| Each first connection needs 5 seconds | The first resolver in the list is dead. The system waits, and then asks the second one |
| Short names are slow | A long search list. Each ending is tried |
| In Kubernetes | See `kubernetes-troubleshooting`, `ndots` |
| Only some names | The servers of this zone are far away or slow |

## G. Takeover

- **Sign:** `shop-old.example.com` shows a foreign page. Or a check finds: CNAME to a cloud service, and the service says "does not exist".
- **Danger:** cookies of the main domain, passwords, a real certificate.
- **Now:** delete the record. Then look when the service was given up, and what was there since then.
- **Prevent:** names are deleted **before** the service. A weekly check of all CNAMEs.

## H. Changed by accident

The zone is in git? Then back in a minute. If not: ask for the old one in history services for DNS, in old exports, in the cache of a resolver that still knows it. And today, put it into git.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

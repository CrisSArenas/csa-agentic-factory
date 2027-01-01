---
name: tls-certificates
description: "Gets, installs, renews and watches TLS certificates so that none of them ever expires by surprise, for websites, APIs, inner services and mutual TLS. Use when a certificate has expired or will expire, for unable to get local issuer, name mismatch or handshake failure, when setting up Let's Encrypt or ACME, an internal CA, mTLS, or TLS versions and ciphers."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# TLS certificates

Certificates fail on a known date, and still surprise everybody. The reason is always the same: nobody knew that this one existed, or renewal worked and the service never loaded the new file. So the work is a complete list, automatic renewal, and a check **from outside**.

## When to use

- A certificate has expired, or will soon
- Browser or program reports a certificate error
- New service, new domain, inner services, mutual TLS
- The plan for shorter lifetimes
- If you don't know if it is the certificate at all, use `network-troubleshooting`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Looking at certificates from outside | Replacing a certificate in production, loading the service again |
| Testing with the test system of the authority (staging) | Revoking one. It works at once, everywhere, and cannot be taken back |

**The private key** never leaves the machine where it was made: not by mail, not in a ticket, not in git. If it was seen by anybody, it is used up: new key, new certificate, revoke the old one.

## It has expired right now

1. Which one is really delivered? `openssl s_client -connect NAME:443 -servername NAME </dev/null | openssl x509 -noout -enddate -subject -issuer`
2. Is there already a new one on the disk? Often yes. Then the service only has to load it again.
3. No? Renew it by the normal way. Look why the automatic one failed (see [failures](references/failures.md)) **before** you try ten times. Authorities have limits.
4. Look from outside again. At **all** servers behind the name.
5. Who else uses the same certificate? Load balancer, CDN, mail, VPN.

Never tell people to click the warning away.

## Steps

### 1. Make the list

From four sources, because each one is incomplete: the public lists of certificates (Certificate Transparency) for your domains, the cloud accounts, a scan of your own networks at the usual ports, and the people. For each: name, place, owner, end, who renews it.

### 2. Choose the authority

Public names: a public one with ACME, such as Let's Encrypt, or the service of your cloud. Inner names: see [decisions](references/decisions.md).

### 3. Choose the proof

| Proof | Take it when |
|---|---|
| HTTP (port 80) | One server that can be reached from the internet |
| DNS | Wildcards, inner servers, many servers. The key for the DNS should be allowed to write only this one record |
| TLS-ALPN (port 443) | Port 80 is not possible |

### 4. Automate everything, including the last step

Renew at two thirds of the lifetime, or when the authority proposes it (ARI). Then **load the service again**, and then check from outside. If one of the three is done by hand, it will fail one day.

The lifetimes get shorter: public certificates may last 200 days at most, 100 from 15 March 2027, and 47 from 15 March 2029. Everything that is renewed by hand today must be automatic by then.

### 5. Deliver the full chain

The server sends its own certificate **and** those in the middle, without the root. Browsers repair a missing one in secret, and programs do not. So never test only with a browser.

### 6. Set TLS

TLS 1.3 and 1.2, nothing older. Take a ready configuration from a known generator, and not one from a blog of 2016. HTTPS only, with a redirect from port 80, and HSTS when everything works: begin with a short time. It cannot be taken back quickly.

### 7. Watch from outside

An alarm at 20 and at 7 days before the end, for what is really **delivered**, and not for the file on the disk. For certificates of 47 or 6 days, take a share of the lifetime: alarm when less than a quarter is left.

## Done when

- The list is complete, each line has an owner and a way of renewal
- One renewal was forced and seen from start to end, including loading
- `openssl s_client` shows a full chain, on all servers behind the name
- The alarm was tested with a certificate that ends soon

## Common mistakes

- Renewed, but the service still has the old one in memory.
- One wildcard with one key on 40 servers. If one is broken into, all are.
- The alarm goes to a person who left two years ago.
- Switching off the check in a program, "only in test". It travels to production.
- Trying again and again against the real authority, until the limit locks you for a week.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Any error message about certificates |
| [references/decisions.md](references/decisions.md) | Authority, wildcard, inner CA, mutual TLS, key type |
| [references/example.md](references/example.md) | From a Sunday outage to a list of 63 certificates |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

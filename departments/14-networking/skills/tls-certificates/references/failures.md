# Certificate failures: sign, cause, proof, repair

## A. Messages

| Message | Cause | Repair |
|---|---|---|
| `certificate has expired` | Nobody renewed it, or the service has the old one in memory. Or the clock of the client is wrong | Compare the delivered one with the file. Load again |
| `unable to get local issuer certificate`, `PKIX path building failed` | The server does not send the one in the middle. Or your own authority is not known to this program | Full chain on the server. For your own authority: add it to the **trust list of this program** |
| `hostname mismatch`, `no alternative certificate subject name matches` | The name is not in the list of names. The old field "common name" does not count anymore | New certificate with all names. Or you reached another server |
| Another, strange certificate | No SNI was sent, and the server took its default one. Or a proxy in between | `-servername`. Look at the issuer |
| `self-signed certificate in certificate chain` | A company proxy opens the traffic | The certificate of the company in the trust list |
| `handshake failure`, `no shared cipher`, `protocol version` | One side is too old, or needs a client certificate | `openssl s_client -tls1_2`, then `-tls1_3`. What is offered? |
| `certificate required`, `bad certificate` | Mutual TLS: the client sends none, or an unknown one | Look at section D |
| `NET::ERR_CERT_REVOKED` | Revoked, by you or by the authority | New one. Find out why |

Programs have their **own** trust lists: Java (keystore), Python (certifi), Node (built in, `NODE_EXTRA_CA_CERTS`), containers (often an old or empty one). "It works in the browser" says nothing about them.

## B. Renewal does not work

| Sign | Cause | Repair |
|---|---|---|
| HTTP proof: 404 or timeout | Port 80 is closed, a redirect goes wrong, or the question reached **another** server behind the load balancer | Send `/.well-known/acme-challenge/` to one place. Or use the DNS proof |
| It fails only with IPv6 | There is an AAAA record, and nobody answers there | Repair it, or delete it |
| DNS proof: wrong value | Not yet everywhere, or the domain is in the name twice | Wait for the servers of the zone. Look at the name with `dig` |
| `CAA` | The record does not allow this authority | Add it |
| `too many certificates`, `rateLimited` | Too many tries. Let's Encrypt: 5 for exactly the same names in 7 days, 50 for a domain in 7 days | Stop. Repair with the **test system**. Then once for real |
| It worked for years, and now it does not | The timer is off, the key for the DNS has expired, the firewall was changed | The log of the client, from the first day of the failure |

## C. Renewed, and still old

Order of search:

1. Does the service load it again? Many need a signal (`reload`), and some a restart.
2. Is there another thing in front: CDN, load balancer, a second server?
3. Is the file the right one? Compare the serial number of the file and of the delivered one.
4. Rights: the service may not read the new file, and keeps the old one silently.
5. Kubernetes: the secret is new. Was the pod told?

## D. Mutual TLS

Both sides show a certificate. Check, one after the other:

- Does the client **send** one? `openssl s_client` shows what the server asks for.
- Does the server know the authority of the client?
- Has the one of the client expired? Nobody watches these. They are not visible from outside.
- Does a proxy in between end the connection? Then the server sees the proxy, and not the client.
- And after that: who **is** this client, and what may he do? A valid certificate is a name, and not yet a right.

## E. Something was seen or stolen

1. New key, new certificate, install, check from outside.
2. Revoke the old one. But: many programs do not ask if one is revoked. So short lifetimes protect better than revoking.
3. How did it get out? Git, backup, mail, a server that was broken into?
4. Look into the public lists: has somebody created a certificate for your domain that you do not know? Then he controlled the DNS or a server for a moment.

## F. The root is the problem

- An old device does not know a new root. Typical: old Android, old Java, printers, payment terminals. Ask the authority for another chain, or update the device.
- Your own root ends in two years, and it is fixed inside 400 devices. Begin now. That is a project, and not a renewal.
- Pinning in an app: the app accepts only one certificate. When it changes, all installed apps stop. Pin, if at all, two keys, and the one of the authority rather than the one of the server.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

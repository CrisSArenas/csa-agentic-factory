# Certificate decisions

## Which authority?

| For | Choice | Why |
|---|---|---|
| Public website or API | Public authority with ACME. Or the service of your cloud, if it ends TLS there | Free, and renews by itself |
| Inner services, seen by browsers of the staff | Public certificate for a name in your real domain, with the DNS proof | No need to install anything on any device. But the name appears in public lists |
| Services among each other, containers, mutual TLS | Your **own** authority: cert-manager, step-ca, Vault, or that of the cloud | Short lifetimes, no names in public |
| Test on your laptop | A local tool such as mkcert | Never take its root to another computer |

"Self-signed and ignore the warning" is not a choice. It teaches people to ignore warnings.

## Your own authority

- The root is made once, stays offline, and signs only the one in the middle. Two people, a safe, a written ceremony.
- The one in the middle signs daily. If it is stolen, replace it, and the root lives on.
- Limit it to your names, if your tools can do that.
- Distribute the root by device management **before** the first service uses it.
- Short lifetimes: hours to days for services. Then you need no revoking.

## One for all names, or one for each?

| | Wildcard `*.example.com` | Many names in one | One for each service |
|---|---|---|---|
| Good | Few to manage | For one website with several names | A stolen key harms one service |
| Bad | The key lies in many places. `a.b.example.com` is not included | One name fails in the proof, and all of them fail | Needs automation |
| Take it | At **one** place: load balancer, CDN | One service | The normal case |

## Which key?

- ECDSA P-256: small and fast. Choose it for new things.
- RSA 2048: if old clients must come. Many servers can offer both.
- New key at each renewal. That is the default of most tools.
- Large companies begin to prepare for quantum computers. For TLS, the exchange of keys comes first, and new versions of browsers and servers already do it by themselves. So: keep the software up to date, and know where your crypto is.

## Where does TLS end?

| Place | Good | Bad |
|---|---|---|
| CDN or load balancer | One place for certificates | Behind it, the traffic is open, if you do nothing |
| There, and **again** to the service | Encrypted all the way | A few more certificates. With your own authority, it is easy |
| Only in the service | Nobody in between can read | No rules by path in the load balancer |

"Inside the company, we don't need it" was true in 2005. An attacker inside the network is the normal case today.

## Which versions and settings?

| Setting | Value |
|---|---|
| Versions | 1.3 and 1.2 |
| Ciphers | The recommended ones of a current generator. For 1.3, nothing to choose |
| HSTS | After everything works: first 300 seconds, then a day, then a year. `preload` only if you are sure for **all** subdomains |
| 0-RTT in TLS 1.3 | Off, unless you know that a repeated request does no harm |

## Lifetimes

| From | Public certificates, at most |
|---|---|
| 15 March 2026 | 200 days |
| 15 March 2027 | 100 days |
| 15 March 2029 | 47 days |

And some authorities offer about 6 days. That is fine if everything is automatic, and if the alarm comes early enough: with 6 days, a renewal that fails on Friday must be seen on Saturday.

## How do I find out when it fails?

Three alarms, independent of each other: the tool that renews reports an error, a check from **outside** sees the end date, and the authority or the public list tells about new ones for your domain.

## Checked

Checked on 2027-01-01: [lifetimes, CA/Browser Forum](https://github.com/cabforum/servercert/blob/main/docs/BR.md), [limits of Let's Encrypt](https://letsencrypt.org/docs/rate-limits/), [its profiles](https://letsencrypt.org/docs/profiles/), [renewal information (ARI)](https://www.rfc-editor.org/rfc/rfc9773), [use of TLS](https://www.rfc-editor.org/rfc/rfc9325), [CAA](https://www.rfc-editor.org/rfc/rfc8659).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

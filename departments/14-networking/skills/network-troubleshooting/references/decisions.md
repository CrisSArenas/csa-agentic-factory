# Decisions in network troubleshooting

## Who is it: the network, the server or the application?

```
Name resolves to the right address?          no -> DNS
Port answers?                 refused        -> server or service
                              timeout        -> firewall, route, host off
Encryption works?                            no -> certificate, proxy, versions
First byte quick?                            no -> application
Large data passes?                           no -> MTU, loss
Everything yes, and users still complain?    -> test from THEIR place
```

Hand it over with facts, not with an opinion: *"Connect takes 12 ms, and the first byte 4.8 s. This is the same from three places."*

## Changing something far away, without locking yourself out

Use at least one of these for every change to a remote firewall, route, interface or VPN:

| Method | How |
|---|---|
| A timer that goes back | Linux: `iptables-apply`, or a job that loads the old rules after 5 minutes. Many routers have a confirmed commit: without your second yes, the old settings return |
| A second way in | Console of the provider, out-of-band access, or a person at the place. **Test it before the change** |
| A restart that goes back | On devices where the running settings differ from the saved ones: save only after the test |

Order: save the old settings, set the timer, change, test **with a new connection**, then confirm. An old open connection continues to work even when new ones are blocked. So it proves nothing.

## Which repair?

| Problem | Good | Tempting, and bad |
|---|---|---|
| A port is closed | Exactly this source, destination and port, with owner and reason | Any to any "until we know more" |
| The certificate is not trusted | Install the right chain | Switch off the check |
| MTU | Allow the needed ICMP, right size at the tunnel | Smaller MTU on every server |
| One bad server behind the balancer | Take it out, and repair the health check that did not see it | Ask users to try again |
| Ports used up | Reuse connections | Only a larger range |
| A wrong name in the cache | Wait for the TTL, or clear the cache at known places | Write the address into the hosts file, and forget it |
| Overlapping networks with the VPN | New addresses for one side, or translation | Single routes on each laptop |

## Before a planned move

- Two days before: lower the TTL of the records to 300 seconds. Afterwards raise it again.
- Keep the old address working for at least twice as long as the old TTL. Some clients ignore it.
- Write down what must work and what must **not** work after the change. Test both lists.

## When to stop and call somebody

- The way goes through a provider or partner: send them the time in UTC, both addresses, the port, and the captures of both ends
- You would have to weaken a protection to go on
- You see signs of an attack: unknown connections, changed DNS records, or a certificate nobody ordered. Change nothing, save the facts, and call the person for security

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

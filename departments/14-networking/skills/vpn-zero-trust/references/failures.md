# VPN failures: sign, cause, proof, repair

## A. IPsec does not come up

Read the log of the side that **answers**, and not of the one that begins. The one that begins mostly sees only "no answer".

| Step | Sign | Cause | Repair |
|---|---|---|---|
| Nothing arrives | No line in the log of the other side | UDP 500 and 4500 closed, wrong address, provider | Capture at the far end |
| First phase | `no proposal chosen` | Encryption, hash or group differ | The common sheet |
| | `authentication failed` | Wrong key, or the wrong **name** (ID): many devices send their inner address behind a translation | Set the ID by hand on both sides |
| Second phase | `TS unacceptable`, or "traffic selector" | The networks are not the same on both sides | Exactly mirrored lists, or route-based with 0.0.0.0/0 |
| | Up, and one network of three does not work | One pair is missing | The same |
| | It works for an hour, and then dies | Renewal of the keys fails: lifetime or group (PFS) differ | Equal values. Test over one complete lifetime |

## B. Up, and no traffic

1. Do the counters of **both** directions rise? Only outgoing: the far side does not answer, or its way back is missing.
2. Route into the tunnel? `ip route get ADDRESS`.
3. Rule in the firewall, also for the tunnel interface?
4. Is the traffic translated (NAT) before it goes into the tunnel? Then it has a wrong sender, and does not fit the list.
5. The target's own firewall: it knows only its local network.
6. In the cloud: route table of the **subnet**, and security group.

## C. WireGuard

It is quiet by design. There is no "connected". Look at the time of the last handshake:

| You see | Cause |
|---|---|
| Never a handshake | UDP port closed, wrong public key, wrong address, or the clock is far off |
| Handshake, and nothing passes | `AllowedIPs`: it is the route **and** the permission. The range must be in the list of the other side too |
| Works until nobody sends for a while | Behind a translation. `PersistentKeepalive = 25` on the side behind it |
| Two clients disturb each other | They have the same key or the same inner address |
| Everything is dead after connecting | `AllowedIPs = 0.0.0.0/0` sends all traffic through it, and the far side does not forward it |

## D. It drops

| Rhythm | Cause |
|---|---|
| After a fixed time | Lifetime of keys, or a forced new login |
| When nobody uses it | No keep-alive. A device in between forgets the connection |
| At high load | The processor of the small firewall, or the line is full |
| When changing Wi-Fi | Normal for old protocols. IKEv2 with MOBIKE and WireGuard survive it |
| Random, one person only | His router, or hotel networks that block UDP. Offer a way over TCP 443 as the last choice. It is slower |

## E. Slow

1. Without the tunnel: how fast is the line between both? Measure.
2. Packet size. Signs: small things quick, large ones hang or crawl. 1,420 is a common start for WireGuard, and 1,400 for IPsec. Then measure. Limit the segments.
3. Processor: a small device can encrypt less than its line can carry. Look at the load during a copy.
4. Distance: one connection over 150 ms is slow, also with a fast line. That is not the tunnel.
5. Everybody through headquarters: a colleague in Lisbon, a cloud in Ireland, a VPN in Warsaw.

## F. Client VPN

| Sign | Cause |
|---|---|
| Login works, names don't | The inner DNS server is not set, or the computer asks another one first |
| One inner server cannot be reached, only at home | The home has the same range. `ip-planning` |
| Since the update, nobody can connect | The client or the certificate of the device. Test updates with five people first |
| The second factor comes again and again, and nobody asked | Somebody has the password. Change it, and look at the log. Do not press "allow" |

## G. Was somebody in there?

Signs: a login from a strange country, a new account on the VPN device, a changed configuration, unknown processes, updates missing for weeks.

- Do not only install the update. An attacker may already be inside, and stays.
- Save logs and a picture of the device before you change anything. Call the people for security: `security-incident`.
- Afterwards: all passwords, keys and certificates that the device knew are used up.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

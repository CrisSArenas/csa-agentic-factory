# Example: the new office cannot open the invoicing tool

*Names and addresses are made up. The addresses belong to ranges reserved for examples and private networks.*

## 1. Five questions

| Question | Answer |
|---|---|
| From where to where? | Office B, 10.40.0.0/16, to `invoices.corp.example`, port 443, through a VPN between the offices |
| What exactly? | The login page appears. After the login, the page loads forever |
| Always? | Yes |
| Who can? | Office A can. Office B can use the wiki, on the same server network |
| Since when? | Since office B opened on Monday |

The fourth answer is the best one: **small things work, and a large page does not.**

## 2. The chain test, in office B

```
$ python scripts/netcheck.py https://invoices.corp.example
ok     name        10.10.5.20                     4 ms
ok     connect     10.10.5.20 port 443            21 ms
ok     encryption  TLSv1.3, valid for 164 days    45 ms
ok     answer      200                            68 ms

No broken step found with a small request.
If larger data hangs, test the packet size: references/commands.md
```

Name, route, firewall and certificate are fine. So no more time for these four.

## 3. Possible causes

| Cause | If true, I would see | Found |
|---|---|---|
| The server is slow | Office A is slow too | No |
| Large packets are lost | 1472 fails, and smaller ones pass | **Yes** |
| A web filter in the office | Another certificate | No, the same one |

```
$ ping -M do -s 1472 10.10.5.20      no answer
$ ping -M do -s 1410 10.10.5.20      no answer
$ ping -M do -s 1372 10.10.5.20      64 of 64 answers
$ ping -M do -s 1392 10.10.5.20      64 of 64 answers
$ ping -M do -s 1393 10.10.5.20      no answer
```

The largest packet is 1392 + 28 = **1420 bytes**. That fits a VPN tunnel. The tunnel is not the mistake. But the server should be told "too large", and it is not.

## 4. Both ends

With a yes from the owner, we capture on the server for one minute:

| Server sends 1500 bytes | The VPN router answers "too large" (ICMP type 3, code 4) | The server sees it |
|---|---|---|
| yes, again and again | yes | **no** |

A firewall in front of the server drops all ICMP. Someone wrote the rule years ago "for security". Office A has no tunnel, so nobody noticed.

## 5. The cause in one sentence

> The firewall in front of the server network drops the ICMP message "fragmentation needed". So the server never learns that the tunnel to office B carries only 1420 bytes, and its large packets are lost.

## 6. The choice

| Option | For | Against |
|---|---|---|
| **Allow ICMP type 3 code 4** to the server network | Repairs the cause, for all tunnels, also future ones | A change at the main firewall |
| Limit the segment size at the tunnel | Quick | Helps only TCP, and only this tunnel |
| Smaller MTU on the server | Quick | Punishes everybody, and is forgotten at the next server |

The owner chooses the first one, in the evening, with a timer that brings the old rules back after 5 minutes.

## 7. The proof

| Test | Before | After |
|---|---|---|
| Invoice page in office B | hangs | 0.9 s |
| Export of 20 MB in office B | hangs | complete |
| Office A | works | works |
| Ping from the internet to the server | refused | still refused |

The last line matters. We opened one message, not ICMP for everybody.

## What to notice

- "Small works, large hangs" pointed to the cause before the first command.
- The chain test was green. That was useful too, because it removed four suspects in a few seconds.
- The quick repair at the server would have hidden the problem until the next office.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

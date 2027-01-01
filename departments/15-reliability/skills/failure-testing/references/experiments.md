# Experiments

All examples are for your own test environment. `END` is the way back. Write it into the plan **before**.

## Machines and copies

| What | How | Should | END |
|---|---|---|---|
| One copy dies | `kubectl delete pod X` | No user notices | Comes back by itself |
| It dies hard, without goodbye | `kubectl delete pod X --grace-period=0 --force`, or `kill -9` | Open requests are repeated elsewhere, nothing twice | The same |
| A node is gone | Drain it, or switch off the machine | Everything is somewhere else within minutes | Switch on |
| A zone is gone | Network rules for this zone. AWS: Fault Injection Service | The two others carry it | Take the rules away |
| All copies start at the same time | Restart of the group | The database survives the rush | |

## Network

```
# 300 ms slower, and 50 ms of variation. On the test machine, as root
tc qdisc add dev eth0 root netem delay 300ms 50ms
tc qdisc del dev eth0 root                                   # END

# 5% of the packets are lost
tc qdisc add dev eth0 root netem loss 5%
```

It hits **everything** on this card, also your SSH. So set the END before by timer: `systemd-run --on-active=5min tc qdisc del dev eth0 root`.

More exact is a small proxy between two services (Toxiproxy): slow, cut off, hanging, half an answer, for one connection only.

| What | Should |
|---|---|
| A needed service is **slow** (5 s) | Patience ends after N ms. The page comes without this part |
| It refuses | The same, at once |
| It answers 200, with rubbish | Is noticed, and not stored |
| It hangs: takes the connection, and says nothing | The most dangerous one. Is there a limit for reading? |
| DNS does not answer | Known names go on |

## Data

| What | How | Should |
|---|---|---|
| Database switches over | Button or command of the provider | Errors below 60 s, then by itself |
| Reading copy is 10 minutes behind | Stop replication | Who has just ordered sees the order |
| Connections used up | Open 200 by hand | Refused quickly, alarm |
| Cache empty | Empty it, in test | Slower, and not dead |
| Queue stands still for an hour | Receivers off | Catches up, in time. Nothing twice |
| A message twice | Send it again | Second one has no effect |

## Machine from inside

| What | How | END |
|---|---|---|
| Disk full | `fallocate -l 20G /var/fill` | `rm /var/fill` |
| Memory short | `stress-ng --vm 1 --vm-bytes 80% --timeout 300s` | Ends by itself |
| Processor busy | `stress-ng --cpu 0 --timeout 300s` | Ends by itself |
| Clock is wrong | In a throwaway machine: 10 minutes ahead | Delete it |
| Certificate has ended | In test, an ended one | The right one |

## People and ways

| What | Should |
|---|---|
| Alarm: a fault at 14:00, only the lead knows | Right person within 5 minutes, page helps |
| The expert may not help today | It works without them |
| The monitoring is off | Somebody notices it |
| Login of the company is off | Emergency access works |
| Going back to the version before | In below 5 minutes, by somebody from another team |

## The cheapest ten for the beginning

One copy dies. Database switches. A needed service slow. The same, hanging. Queue stands. Message twice. Disk full. Certificate ends. Alarm arrives. Going back. That is one afternoon each, and most teams find something in six of them (our estimate).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

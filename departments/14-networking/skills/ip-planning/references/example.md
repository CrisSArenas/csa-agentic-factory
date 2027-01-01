# Example: two companies and a cluster

*Made up. The arithmetic is real.*

## 1. The situation

A company with 3 sites and AWS buys another one with 2 sites and Azure. Both must share a directory, a wiki and a ticket system. And a new Kubernetes cluster shall be built.

## 2. What exists

`plan.csv`, collected in two days:

```
cidr,name,owner,parent
10.0.0.0/16,AWS production,A,
10.1.0.0/16,HQ,A,
10.2.0.0/20,Branch 1,A,
10.2.16.0/20,Branch 2,A,
10.0.0.0/16,Azure production,B,
10.1.0.0/20,B head office,B,
192.168.1.0/24,B branch,B,
172.17.0.0/16,Docker default,all,
```

```
$ python scripts/ip_plan.py plan.csv
OVERLAP  10.0.0.0/16 (AWS production) and 10.0.0.0/16 (Azure production)
OVERLAP  10.1.0.0/16 (HQ) and 10.1.0.0/20 (B head office)
HOME     192.168.1.0/24 (B branch) is common in homes. VPN users will have trouble
8 ranges, 2 overlaps, 1 warning
```

Exactly the two that matter. Both clouds had taken the range from the example in the guide.

## 3. What must really be connected?

Not "both networks". Three services. So:

| Step | What | When |
|---|---|---|
| 1 | The three services get a private endpoint in the other cloud. No routing between the networks | Week 2 |
| 2 | B's head office, 45 devices, gets a new range | Week 6, one Saturday |
| 3 | New things in Azure begin in a new, clean range | From today |
| 4 | The old Azure network empties within a year | Date in the calendar |

An idea that we dropped: translating both networks into each other. It works, but after that, each log has two truths, and each fault needs two people.

## 4. The new plan

```
10.0.0.0/8
  10.0.0.0/14      old, A: no new networks
  10.32.0.0/11     cloud
    10.32.0.0/14     AWS
    10.36.0.0/14     Azure
  10.64.0.0/11     sites, a /20 each
```

A /11 has 2,097,152 addresses. 10.32.0.0/11 ends at 10.63.255.255, so 10.64.0.0/11 begins right behind it. In 10.64.0.0/11 there is room for 2^(20-11) = 512 sites. They have 5.

## 5. The cluster

60 nodes in two years, and up to 50 pods on each. The pods get addresses from the network.

```
60 x 50 = 3,000 pods, plus 60 nodes           = 3,060
during an update: 25% more nodes               = 3,825
in 3 zones: each zone must carry half, if one dies: 1,913
each zone: a /20 has 4,096 - 5 = 4,091 usable  -> 47% used
```

The first draft had said "/24 for each zone". That are 251 addresses: full with the fifth node.

| | Range |
|---|---|
| Nodes and pods, zone a | 10.32.0.0/20 |
| zone b | 10.32.16.0/20 |
| zone c | 10.32.32.0/20 |
| Free, for the same size once more | 10.32.48.0/20 to 10.32.80.0/20 |
| Services of the cluster | 10.35.0.0/20, not overlapping with anything |

## 6. The Saturday in B's head office

Found before, with 30 days of logs on the old addresses: 45 devices in the plan, and **52** in reality. The seven unknown ones were a door system, two cameras, a heating, and three test computers under a desk.

New range beside the old one on the router. Names in the DNS changed, TTL 300 since Thursday. At 14:00, everything was moved except the heating: its address is fixed in the device, and only the maker can change it. It stays in the old range behind its own rule, until he comes.

## 7. After half a year

| | Before | After |
|---|---|---|
| Overlaps | 2 | 1 (the emptying Azure network) |
| Lines in the routing table between both | | 4 |
| Time to get a new range | 2 days and 3 mails | A change in git, checked by the script |

## What to notice

- The question "what must really talk?" saved a large project.
- The arithmetic for the cluster took 5 minutes. The wrong size would have meant a new cluster.
- The plan was wrong by seven devices. The logs knew it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

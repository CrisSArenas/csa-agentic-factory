# Decisions for addresses

## Which ranges may I use?

| Range | For | Careful |
|---|---|---|
| `10.0.0.0/8` | The company. 16.7 million addresses | Everybody begins with 10.0 and 10.1. Start somewhere else, such as 10.32 |
| `172.16.0.0/12` | Second choice: labs, a partner network | Docker uses 172.17 and the following ones |
| `192.168.0.0/16` | Homes. Small things that are never connected | Overlaps with every home office |
| `100.64.0.0/10` | Shared space of internet providers | Some clouds and VPN products use it. Possible for pods, if no provider behind you uses it |
| `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | Examples in documents | Never on a real device |
| `169.254.0.0/16` | Without a server, and cloud metadata | Seeing it on a laptop means: no address from DHCP |
| `fd00::/8` | Private IPv6 | Take a **random** one. Then a merger causes no overlap |
| Your own public IPv6 block | The normal case for IPv6 | From your provider, or your own |

If somebody uses other public addresses inside, plan to leave them. It works until it does not.

## How large, in the cloud?

Begin with a /16 for each environment in each region, if your plan allows it. Changing it later is hard, adding a second range is possible but ugly.

Example for three zones, in `10.32.0.0/16`:

| Part | Size | Number | Addresses together |
|---|---|---|---|
| Private, for clusters and servers | /19 | 3 | 24,576 |
| Data | /22 | 3 | 3,072 |
| Public, load balancers | /24 | 3 | 768 |
| Free | | | 37,120 |

24,576 + 3,072 + 768 = 28,416, and 65,536 - 28,416 = 37,120. More than half stays free. That is right.

## How large, for Kubernetes?

Two ways, with a very different need:

| Kind | Pods get | You need in the network |
|---|---|---|
| Addresses from the network itself (default in EKS, possible in AKS) | Real ones | Nodes + **all pods** |
| Overlay | Their own range, only inside the cluster | Nodes only |

Calculate the first: 40 nodes x 30 pods = 1,200, plus the reserve that each node keeps, plus double during an update: about 3,000. So a /20 (4,096), and not a /24 (256).

With an overlay, the pod range is usually /14 to /16. Each node takes a fixed part, often a /24. So a /16 gives 256 nodes and no more. The range for services must not overlap with anything either. **All three cannot be changed later without a new cluster.**

## Two networks overlap. What now?

| Way | Good for | Price |
|---|---|---|
| Change one side | The best, if it is small or new | Work, and one weekend |
| Publish single services, for example with a private link of the cloud or a proxy | They need only three services from each other | No routing at all. Often this is enough |
| Translate addresses in both directions | To bridge until the change | Hard to debug. Write down the end date |
| IPv6 between both | New systems | Both must know it |

Ask first: must the **networks** be connected, or only some services?

## When a subnet is full

1. Is it really full? Look at the leases that nobody uses: shorten the time of DHCP. In the cloud, look for forgotten interfaces.
2. Is the neighbor free? Then make it larger: a /24 becomes a /23. On paper this is easy. On the devices, every mask must change.
3. In the cloud: a second range for the network, and new things go there.
4. For clusters: a new, larger subnet, move the nodes, leave the old one.

## IPv6, the short way

- Plan /48 for each site, /64 for each VLAN. A /48 has 65,536 VLANs. You will not run out.
- Number the VLANs as in IPv4: VLAN 110 becomes `2001:db8:5:110::/64`. Readable beats clever.
- Order: internet edge, then public services, then staff, then servers.
- From the first day: the same firewall rules, monitoring and logs as for IPv4.
- Do not use private IPv6 with translation, only because you are used to it.

## Checked

Checked on 2027-01-01: [private IPv4](https://www.rfc-editor.org/rfc/rfc1918), [shared space](https://www.rfc-editor.org/rfc/rfc6598), [examples](https://www.rfc-editor.org/rfc/rfc5737), [private IPv6](https://www.rfc-editor.org/rfc/rfc4193), [/31 links](https://www.rfc-editor.org/rfc/rfc3021), [/127 links](https://www.rfc-editor.org/rfc/rfc6164), [AWS subnets](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html), [Azure networks](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-faq).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

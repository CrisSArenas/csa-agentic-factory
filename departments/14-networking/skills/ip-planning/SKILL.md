---
name: ip-planning
description: "Plans IPv4 and IPv6 addresses for sites, clouds, VPNs and Kubernetes so that nothing overlaps and there is room to grow. Use when choosing CIDR ranges, subnets or VLANs, when a VPC, VNet or cluster needs addresses, when networks overlap after a merger or with a VPN, or when addresses run out."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# IP planning

Addresses are cheap to plan and very expensive to change. The two classic accidents are always the same: two networks with the same range must suddenly be connected, and a subnet that was "big enough" is full. Both are decided on the first day.

## When to use

- A new site, VPC, VNet, VPN or cluster needs a range
- A merger, a partner or a second cloud must be connected
- Addresses run out, or nobody knows which ones are free
- IPv6 should begin
- Not for the zones themselves. Use `network-design`

## Safety first

Planning is free. Changing the address of a running system needs a yes, a list of everything that has the old address written down, and a way back. Nobody ever knows all places.

## Steps

### 1. Collect what exists

Every range in use, **also the ones you don't own**: partners behind a VPN, home networks of the staff (`192.168.0.0/24`, `192.168.1.0/24` and `192.168.178.0/24` are everywhere), container networks (`172.17.0.0/16` by default in Docker), and ranges of cloud services.

Put them into a file with the columns `cidr,name,owner,parent`, and check it:

```
python scripts/ip_plan.py plan.csv
python scripts/ip_plan.py plan.csv --free 10.40.0.0/14 --size 20
```

It finds overlaps and ranges that are written wrong, shows how full a block is, and proposes free ones. It only reads the file.

### 2. Ask how much it will be

For each place: devices now, in three years, and **what multiplies**. In Kubernetes, each pod may need an address. In the cloud, load balancers and private endpoints take some too. In a wireless network, count three devices for each person.

Then take double. An unused private address costs nothing.

### 3. Cut large blocks from top to bottom

Order by place, so that one route covers a whole region:

```
10.0.0.0/8        company
  10.32.0.0/11      cloud, Europe
    10.32.0.0/14      production
      10.32.0.0/16      shop
        10.32.0.0/20      zone a, private
```

- Give each level a full block, and leave the **neighbor free** for growth.
- Cut at /16, /20, /24. Your colleagues can read these without a calculator.
- Do not give a meaning to single digits that breaks later ("the third number is the floor").

### 4. Choose sizes that fit

| Prefix | Addresses | Normal use |
|---|---|---|
| /16 | 65,536 | One environment in the cloud, one large site |
| /20 | 4,096 | Subnet for clusters |
| /24 | 256 | One VLAN with up to about 200 devices |
| /27 | 32 | Small group of servers, management |
| /31 | 2 | Link between two routers |

Clouds keep some for themselves: AWS and Azure take **five** in each subnet. In AWS, a subnet can be from /28 to /16.

### 5. Plan IPv6 beside it

Every site gets a /48, and every VLAN a /64. Always /64, also for three devices. You do not count devices in IPv6, you count networks. Links between routers can have a /127.

### 6. Write it where machines can read it

One source of truth: a tool such as NetBox, or a file in git with a check in the build. Not a spreadsheet with four versions. Each range has an owner, a purpose and a date. Automation takes the next free one from there.

### 7. Check before you give it out

- The script says no overlap
- The routers and the VPN do not know it yet: `ip route get ADDRESS`, and a look at the routing table
- It is not in the list of a partner

## Done when

- The file is complete, the check is green, and it runs on each change
- Every block has a free neighbor, or a reason why not
- The next person can find a free /24 in one minute, without asking

## Common mistakes

- Every team takes `10.0.0.0/16` for its first cloud network, because the guide shows it.
- `192.168.1.0/24` for an office, and then VPN users at home cannot reach it.
- A cluster in a /24. It is full with the third node.
- A new range for each new need, somewhere. After five years, the routing table has 400 lines.
- Public addresses of others used inside, "because nobody notices". One day, a customer lives there.
- Solving an overlap with double address translation, and leaving it forever.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Which range, sizes for the cloud and clusters, overlap, IPv6 |
| [references/failures.md](references/failures.md) | Overlap, full subnet, strange routes |
| [references/example.md](references/example.md) | A complete plan, with the arithmetic |
| `scripts/ip_plan.py` | Check a plan, find free blocks |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

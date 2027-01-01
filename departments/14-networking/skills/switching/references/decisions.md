# Switching decisions

## Spanning tree: which one, and how?

| Kind | Take it when |
|---|---|
| Rapid (RSTP) | One maker or several, few VLANs. The normal choice |
| For each VLAN (Rapid-PVST) | Only Cisco, and you want different ways for different VLANs |
| MST | Many VLANs, several makers. Needs exactly the same settings on all |
| Old one (802.1D) | Never on purpose. It needs 30 to 50 seconds |

Always: root and deputy by hand, in the middle of the network. BPDU guard on edge ports. Root guard towards switches that must never become root.

Better still: build it so that there is nothing to close. Two links to a **pair** of switches that act as one (MLAG, stack), or routed links. Then spanning tree is only the safety net.

## Stack, pair or single?

| | Stack | Pair (MLAG, vPC) | Single ones |
|---|---|---|---|
| Runs as | One device | Two devices that work together | One each |
| Good | Simple, one address | An update is possible without a stop | Simplest |
| Bad | An update or a fault of the software can stop **all** of it | More to understand | One dead switch is a dead area |
| For | Access on one floor | Core, servers | Small sites |

## Trunk or access port?

- Devices: always an access port. An access point or hypervisor with several networks: a trunk with an **exact** list.
- Never let the devices decide between them if it is a trunk. Switch the negotiation off.
- Native VLAN: a number that nobody uses. Or mark everything.

## Link aggregation

- LACP, active on both sides. Not "always on".
- It brings reserve, and room for **many** connections. One single large copy does not get faster.
- Two links of 10 Gbit/s at 70% are not redundant. If one dies, 14 Gbit/s want to go through 10.

## Who may plug in?

| Level | How | Good against |
|---|---|---|
| 1 | Unused ports off | Visitors |
| 2 | Limited number of addresses for each port | The small switch under the desk |
| 3 | **802.1X**: the device shows a certificate | Strangers, and your own devices that are not managed |
| 4 | 802.1X, and the answer chooses the VLAN | The same port for everybody |

Begin 802.1X in watching mode for some weeks. You will find printers, door systems and projectors. For these, there is a list by MAC address, in a zone with few rights, because addresses can be faked. And decide what happens when the login server is dead: normally, everybody in a small emergency VLAN.

## Limits worth setting everywhere

| Setting | Against |
|---|---|
| BPDU guard on edge ports | Loops, and strange switches |
| Storm control | The effect of a loop |
| DHCP snooping | The second DHCP server |
| ARP inspection | Somebody who pretends to be the gateway. Needs DHCP snooping first |
| Router advertisement guard | The same for IPv6 |
| Time, central logs, login by account | The question "who changed this, and when?" |

Order: first in one small area. ARP inspection will cut off every device with a fixed address that is not in the list.

## Jumbo frames

Only for storage or copying inside a data center, in their own VLAN, and on **every** device on the way. One that does not know them causes faults that are hard to find. Without a measured gain: leave it.

## Power over the cable

Calculate before you buy: 24 access points x 25 W = 600 W. A switch with 370 W budget starts 14 of them. Which ten stay dark is decided by the order of the ports, or by the priority that you set.

## Names and descriptions

`floor2-rack1-sw1`, and each port: what is there, which panel, since when. A description that is wrong is worse than none. So take it from the neighbor protocol by script, and not by hand. See `network-automation`.

## Checked

Checked on 2027-01-01: [problems with spanning tree, by Cisco](https://www.cisco.com/c/en/us/support/docs/lan-switching/spanning-tree-protocol/10556-16.html). Commands and defaults differ between makers and versions. Look them up for your device before you type.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

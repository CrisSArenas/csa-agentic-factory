---
name: switching
description: "Plans and repairs switches, VLANs, trunks, link aggregation and spanning tree, and stops loops and unknown devices. Use when a floor or rack is down, all switch lights blink, devices lose contact every few minutes, a VLAN does not reach a port, a trunk or port channel does not come up, or when configuring access ports, PoE, 802.1X or voice VLANs."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Switching

Switches are fast and trusting. They learn who is where, and send everything they don't know to everybody. That is why one wrong cable can stop a whole building in two seconds. Good switching means: small areas, clear ports, and protection against the cable that somebody will plug in one day.

## When to use

- A floor, a rack or a VLAN is down or unstable
- New switches, VLANs, trunks or port channels
- Loops, and devices that jump from port to port
- Access control at the port, voice, power over the cable
- Not for the way between networks. Use `routing`. Not for zones. Use `network-design`

## Safety first

| Free to do | Needs a yes and a way back |
|---|---|
| Showing ports, counters, MAC addresses, spanning tree, neighbors | Any change on an uplink or trunk |
| | Changing VLANs on trunks. On many devices, `switchport trunk allowed vlan 30` **replaces** the whole list. The word `add` is missing, and the building is down |
| | A new switch in the network. Its old settings can become the new truth for all |

Is a loop running now? Then act at once: pull the newest cable, or switch off the port with the most broadcast. That is an emergency. Write down what you did.

## Steps

### 1. Where does it stop?

One device, one port, one switch, one VLAN, or everything? This question decides where to look:

| What is affected | Look at |
|---|---|
| One device | Cable, port, its VLAN, its power |
| One switch | Its uplink, its power |
| One VLAN, on several switches | The trunk list, the gateway, DHCP |
| Everything, suddenly | A loop |
| Everything, a little, again and again | Spanning tree calculates again |

### 2. From the cable upwards

1. Is the port up? Speed and duplex as expected? 100 Mbit/s instead of 1 Gbit/s means a bad pair in the cable.
2. Do error counters **rise**? Look twice, with a minute between. Old numbers say nothing.
3. Does the switch learn the MAC address on this port?
4. Is it in the right VLAN, on this port **and** on each trunk up to the gateway?
5. Does the gateway answer?

### 3. Draw the real connections

`show lldp neighbors` (or `cdp`) tells who is really at the other end. Compare it with the picture. This often ends the search.

### 4. Look at spanning tree on purpose

- Who is the root? It must be the switch in the middle, set by hand with a low value. Otherwise, the oldest switch in the cupboard may win.
- Which ports are closed, and is this what you want?
- How often has it changed, and through which port did the last change come?

### 5. Make each port clear

| Kind | Settings |
|---|---|
| Device port | One VLAN, no trunk, edge mode, **BPDU guard**, limit for broadcast |
| Uplink | Trunk with an exact list, native VLAN that nobody uses, both sides the same |
| Unused | Off, in a dead VLAN |
| Towards another company | No spanning tree, no neighbor protocol, routed if possible |

BPDU guard switches off an edge port when a switch appears there. This one line prevents most loops.

### 6. Change with care

Save the configuration. Use the timer. On a trunk, add one VLAN at a time, on both ends. Test it. Save it to the device **and** to git. A forgotten "write" is discovered at the next power cut.

### 7. Prove it

Traffic from a real device in the VLAN to its gateway and back. Counters stand still. Spanning tree has not changed for an hour. And pull one uplink.

## Done when

- The cause is a port, a cable or a line of configuration, and not "switch restarted, now it works"
- Each edge port has BPDU guard, and the root is set by hand
- The picture, the descriptions of the ports and reality say the same

## Common mistakes

- Switching off spanning tree because "it made trouble". It was the smoke alarm.
- Restarting the switch before looking at the counters and the log.
- A small switch under a desk, connected twice "so that it is faster".
- Auto-negotiation on one side, and fixed values on the other.
- A port channel, and only one side knows about it.
- VLAN 1 for everything.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Loop, flapping, VLAN missing, errors, PoE |
| [references/decisions.md](references/decisions.md) | Spanning tree, aggregation, access control, stacks |
| [references/example.md](references/example.md) | A building that stood still each Tuesday |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

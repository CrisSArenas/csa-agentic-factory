# Switching failures: sign, cause, proof, repair

## A. A loop

- **Sign:** everything in one area is dead at once. All lights blink together. The processor of the switches is at 100%, and you can hardly log in.
- **Now:** connect by console. Look at the ports with the highest number of broadcasts per second. Switch off the edge port among them. Cannot log in? Pull the uplinks of one floor after the other, until it is quiet. The last one leads to the loop.
- **Cause:** a cable from wall to wall, a small switch connected twice, a telephone with both plugs in the wall, a computer that connects its two cards.
- **Prove:** the same MAC address jumps between two ports. The log says "MAC flapping".
- **Repair:** pull the cable. Then BPDU guard, loop detection, and a limit for broadcast on all edge ports.

Small switches without management do not speak spanning tree. They may simply pass the packets on, and then BPDU guard sees its own, and closes the port. That is what you want.

## B. Short breaks, again and again

- **Sign:** each few minutes, connections stand still for some seconds.
- **Prove:** the counter of topology changes rises. The switch tells through which port the last one came. Follow it from switch to switch.
- **Cause 1:** an edge port without edge mode. Each time a computer starts, the network "changes".
- **Cause 2:** a loose cable on an uplink.
- **Cause 3:** the wrong root. A small old switch decides for the building, and restarts each night.
- **Repair:** edge mode for device ports, change the cable, set the root by hand.

## C. A VLAN does not arrive

Go from the device to the gateway, and check at **each** step:

1. Is the port in this VLAN?
2. Does the VLAN exist on this switch at all?
3. Is it in the list of the trunk, on **both** ends?
4. Is it closed by spanning tree on this link?
5. Does the gateway have an address in it, and is its interface up?
6. Does DHCP answer? On a routed gateway, the relay address is often forgotten.

The MAC table shows how far it gets: where the switch no longer knows the address, there is the gap.

**Native VLAN differs at both ends:** traffic without a mark changes into another VLAN. Two networks are then connected without anybody knowing.

## D. Port channel

| Sign | Cause |
|---|---|
| It does not come up | One side waits (passive), and the other too. Or different speeds |
| Only one link carries traffic | Normal for few connections: each one stays on one link. The choice is by addresses |
| It is up, and half of the traffic is lost | One side has a channel, and the other has single ports. Use LACP. It notices this |
| Loops after connecting | Without LACP ("on"), a wrong cable is not noticed |

## E. Errors on a port

| Counter that **rises** | Meaning |
|---|---|
| CRC, input errors | Bad cable, plug, optics or a damaged port. Change one after the other |
| Late collisions | Duplex differs on both sides |
| Output drops | The link is too small for short peaks. Look at the busiest second, and not at the average |
| Giants, oversize | Larger packets than the port allows. Jumbo frames must be the same everywhere in this VLAN |

## F. The port switches itself off

`err-disabled`, or similar. The log tells the reason:

| Reason | Meaning | What to do |
|---|---|---|
| BPDU guard | Somebody connected a switch | Go there and look. Do not only switch it on again |
| Port security | More devices than allowed | The same |
| Power | More PoE than possible | Count: devices x watts against the budget of the switch |
| Link flap | It goes up and down too often | Cable, or a device that saves energy |

Automatic recovery after 5 minutes is fine for a flap. For BPDU guard it gives you a loop every 5 minutes.

## G. The wrong device answers

- **Two devices with the same address:** the ARP table changes between two MAC addresses. Look for the port of the second one.
- **A second DHCP server:** people get strange addresses and a strange gateway. Mostly a small router that was plugged in the wrong way round. Find its MAC address and its port. Then switch on DHCP snooping: only the real server may answer.
- **Somebody listens:** false ARP answers for the gateway. Save the facts, and tell the people for security. DHCP snooping and ARP inspection prevent it.

## H. New switch, old building

- It came from another place with its old settings. In some protocols that distribute VLANs (VTP), a newer number wins, and the list of the whole building is overwritten. Before connecting: delete everything, switch off such protocols.
- Mixed makers: check spanning tree. One maker calculates for each VLAN, and the other for groups (MST). Agree on one kind.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

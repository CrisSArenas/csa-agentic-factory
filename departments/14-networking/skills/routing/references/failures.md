# Routing failures: sign, cause, proof, repair

## A. One direction only

- **Sign:** the ping leaves, and no answer comes. Or: TCP hangs, and the server shows a half-open connection.
- **Prove:** capture at the target. Does the packet arrive? Then look there for the route **back** to the sender.
- **Typical:** a new site, whose range nobody has told the other side. A server with two network cards. A VPN that knows only one direction.
- **With a firewall in between:** the answer takes another way, and a firewall sees an answer without a question. It drops it. Both directions must pass the same pair.

## B. The wrong way

Ask the router for exactly **this** address. Then:

| You see | Cause | Repair |
|---|---|---|
| A more exact route than expected | Somebody announces a part. Often a VPN, a test, or a forgotten static route | Find the source. Remove it there, and not with one more exact route |
| The right one is missing | The neighbor does not send it, or a filter stops it | Compare what he sends with what you accept |
| It is there, and is not used | The next hop cannot be reached, or another source is more trusted | Look at the next hop first |
| Right here, wrong one step later | Each router decides alone | Go to the next one, and ask the same |
| `traceroute` shows a strange address | A router answers from another interface | Often harmless. Look at the route, and not only at the trace |

## C. OSPF neighbor

| State | Meaning | Look at |
|---|---|---|
| Nothing | They do not hear each other | Same VLAN? Passive interface? A rule that drops protocol 89? |
| `INIT` | One direction only | Filter, or multicast that is lost |
| `2-WAY` | Normal between two that are neither leader nor deputy | Nothing to do |
| `EXSTART`, `EXCHANGE`, and it stays | The packet sizes (MTU) differ | Same MTU on both sides |
| `FULL`, and routes are missing | Type of area, filter, or the network is not included | Look at the database of both |

Must be equal: area, times, mask, type of network, authentication. Each router needs its **own** id. Two with the same id cause faults that look like ghosts.

## D. BGP neighbor

| State | Look at |
|---|---|
| `Idle` | No route to the neighbor, or it is switched off, or the limit of routes closed it |
| `Active` | It tries, and nobody answers: port 179, wrong address, wrong source address |
| `OpenSent`, `OpenConfirm`, and back | Wrong AS number, wrong password, different abilities |
| `Established`, and 0 routes | The filter. Or the neighbor has nothing to send. On new systems: no rule exists, so nothing is accepted |

Between inner neighbors: routes that you learned from one are not passed to the next. Everybody needs a connection to everybody, or a route reflector. And the next hop from outside must be known inside.

## E. It comes and goes

- **Prove:** write down the times. Each 180 seconds? Then the small packets of the protocol get through, and the large ones do not: MTU. Each time at high load? The line is full, and the protocol loses too: give it priority.
- **A route that learns itself:** the way to the neighbor goes through the neighbor. The tunnel comes up, learns a route to its own end through itself, and dies. Repair: an exact static route for the end of the tunnel.
- A line that flaps: hold it down for some minutes, and repair it in peace.

## F. Loops

- **Sign:** `traceroute` shows the same two addresses again and again. "TTL expired".
- **Common cause:** A sends the unknown to B by a default route, and B sends the range back to A, because A announced it as a whole.
- **Repair:** where a range is announced as a summary, add a route for this summary into nothing (null, blackhole). Unknown parts then end there.

## G. Too much

| Sign | Cause | What now |
|---|---|---|
| The neighbor was closed: too many prefixes | He sent you more than agreed. Perhaps by mistake everything he knows | Call him. Do not simply raise the limit |
| Foreign traffic goes through your line | You announce what does not belong to you | Close the outgoing filter **now**. Then look for the cause |
| The memory of the router is full | The complete table of the internet on a small device | Take the default route, and perhaps some important parts |
| Others announce your range | A mistake or an attack | Announce the more exact parts yourself, call the provider, keep the proof. RPKI makes this harder |

## H. After the repair

Is the traffic back on the good way, in **both** directions? Look at the counters of the links, and not only at the tables. And take away the help routes of the night. Each one is the riddle of next year.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

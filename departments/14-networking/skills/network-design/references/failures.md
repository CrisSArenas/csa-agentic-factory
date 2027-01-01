# Design mistakes: how you notice, and what to do

Use this as a checklist for a review. Ask for evidence, and not for opinions.

## A. Hidden single points

| Looks redundant | And is not, because | How to check |
|---|---|---|
| Two internet providers | Both rent the same fiber, or enter through the same wall | Ask for the way of the cables, in writing |
| Two firewalls | Same power strip, same switch below them | Follow the cords with your hand |
| Two links to the same switch | The switch is the single point | Draw it, and take away each box in turn |
| Two DNS servers | Two virtual machines on one host | Where do they run right now? |
| Cloud in two zones | The gateway or the address translation exists in one only | Look at the routes of each subnet |
| The second device was there for 4 years | It never had the newest configuration | Compare, and switch over on purpose |

## B. Too slow to switch over

- **Sign:** "It is redundant", and everybody waited for 50 seconds.
- **Cause:** default times. Old spanning tree, slow detection of a dead neighbor, a name with a long TTL, sessions that must begin again.
- **Prove:** ping each 200 ms to several targets while you pull the plug. Count.
- **Repair:** rapid spanning tree, routed links, quick detection (BFD), and sessions that are kept in step between both firewalls.

## C. It works, and then half of it does not

| Sign | Cause |
|---|---|
| Large files fail, small ones pass | Tunnels make the packet larger than the path allows. See `network-troubleshooting` |
| One direction is fine, the other not | The way back takes another firewall, which has never seen this connection |
| Voice is bad when a backup runs | No priorities, or the line is simply too small at that hour |
| Every few days, one floor stops for a minute | A loop that spanning tree finds again and again. Somebody connected a small switch twice |

## D. Zones that protect nothing

| Sign | What to do |
|---|---|
| A rule "any to any" between zones, "for now", since 2019 | Look at the log for 30 days. Write the real flows. Close the rest |
| Cameras, doors and printers are with the users | Own zone, no way to the internet, only the needed server |
| Everybody reaches the login page of the switches | Management zone |
| The guest network is a VLAN on the same firewall, with a forgotten rule | Test it: connect as a guest, and try to reach ten inner addresses |
| IPv6 is open | Test the same ten, with IPv6 |
| Servers can call any address in the world | Close outgoing traffic. It is the way out for stolen data |

## E. Nobody can run it

| Sign | Repair |
|---|---|
| One person knows everything | Pictures, and a second person who does the next change alone |
| Each site is different | One template. Bring the sites there one by one |
| Changes are made on the device, at night, without a note | Configuration in git. A comparison each day |
| No backup of the configuration | Today. See `network-automation` |
| The monitoring says "green", and users complain | It tests devices, and not the way of the user |
| Devices without support of the maker | A list with end dates, and a budget each year |

## F. Growth

- Addresses are used up, and a second range is glued on. See `ip-planning`.
- A switch in the middle carries everything. Look at the busiest hour. Above 70% for weeks means: order now. A rule of thumb.
- Traffic to the cloud goes through headquarters, and back. Measure how much. Often it is the largest part of the line.

## G. After a break-in

Ask: how far could somebody get from **one** infected laptop? Draw it. Each arrow that should not be there is a task. Backups, hypervisors and the management of the network are the three places that must not be reachable. An attacker looks for exactly these.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

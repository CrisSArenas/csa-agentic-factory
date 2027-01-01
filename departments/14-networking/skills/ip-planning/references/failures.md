# Address failures: sign, cause, proof, repair

## A. Overlap

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| With VPN, one server cannot be reached from **some** homes | The home uses the same range as the office | Ask for the address of the laptop. `route print` or `ip route` shows two ways | A more exact route for this server, for now. New office range, later |
| The VPN between two companies is up, and nothing answers | Both have `10.0.0.0/16` | Compare both lists | See "Two networks overlap" in [decisions](decisions.md) |
| A container cannot reach a server in `172.17.x.x` | The bridge of Docker has the same range | `docker network inspect bridge` | Another range in the settings of Docker, before the rollout |
| The cloud refuses to connect two networks | They overlap, also if only in a small part | The script | New network for the smaller side |
| A public website does not open, from inside only | Its address is used inside | Compare with your own ranges | Leave that range |

## B. Full

| Sign | Look at | Repair |
|---|---|---|
| New laptops get `169.254...` | No free address at the DHCP server, or no answer from it | Number of leases. Shorter lease time for guests, such as 2 hours |
| Kubernetes: pods stay in `ContainerCreating`, "failed to assign an IP address" | The subnet is full | Count free addresses. A larger subnet for new nodes, or prefixes for each node, or an overlay |
| A load balancer cannot be created | It needs free addresses in the subnet (8 in AWS) | Its own small subnets for such things |
| "We have plenty", and it is full | Counted without the multiplying things | Count what is really used, over a week |

## C. Wrong size or border

| Sign | Cause |
|---|---|
| Two devices in the same VLAN do not see each other, and everybody else does | Different masks. One thinks /24, and the other /23 |
| `10.1.5.0/22` is refused | A /22 begins at a multiple of 4: 10.1.4.0/22. The script shows the right one |
| The device with .0 or .255 in the middle of a /23 is not reached by an old system | The address is valid. The old system does not know it. Do not use these two |
| A router uses the wrong way for some addresses | A more exact route wins. Look for a forgotten /25 or a default route of a tunnel |

## D. The plan and reality differ

- **Sign:** "The plan says free", and something answers.
- **Prove:** compare the plan with the routing tables, the DHCP server, the cloud accounts and the neighbor tables of the routers. Ping alone is not enough, because many devices do not answer.
- **Repair:** write it down with an owner. Nobody knows it? Look at the traffic for two weeks before you switch it off.
- **Prevent:** ranges are only created by code that takes them from the plan.

## E. Changing addresses

Places that are always forgotten:

1. Firewall rules, also at partners
2. Allow-lists in other systems and at customers
3. Settings files with an address, and not a name
4. Certificates with an address inside
5. Monitoring, backup, licenses
6. Scripts on the laptop of a colleague
7. Printers, doors, cameras

**Way:** give the new address **beside** the old one, if possible. Move names first (`dns`, low TTL). Watch who still uses the old one for 30 days. Then take it away. The log tells you whom to call.

## F. IPv6 surprises

| Sign | Cause |
|---|---|
| Long waits, then it works | There is an IPv6 address in the DNS, and the way is broken. See `network-troubleshooting` |
| The firewall is closed, and a service is reachable | It was closed for IPv4 only |
| A computer has five addresses | Normal: link-local, stable, temporary. Logs need the time to find the person |
| Devices get an address that you did not plan | Somebody sends router advertisements. Switch on the protection for that in the switches |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

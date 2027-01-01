# Firewall failures: sign, cause, proof, repair

## A. The rule is there, and it does not work

Ask the firewall itself: most have a test ("which rule would this packet take?") and a log. Then:

| Cause | Prove | Repair |
|---|---|---|
| An earlier rule fits first | The log names the number of the rule | Move the exact rule up, or correct the earlier one |
| The firewall sees another address than you think | Translation (NAT) before or after the check? The log shows the real one | Write the rule with the address that it sees |
| The traffic does not pass this firewall at all | No line in the log, and the counter stands still | Look at the way: `routing` |
| The answer takes another way | Half-open connections, "no state" in the log | Same way in both directions |
| A second firewall: on the machine, in the cloud, at the provider | Capture at the target. Nothing arrives? Then it is before it | Find it, and open it there |
| The service listens only on `127.0.0.1`, or not at all | Connection refused, at once | Not a firewall problem |
| An old connection is still in the memory | New ones work, and the old one does not. Or the other way round | Delete this state, or begin again |
| IPv6 is used | The log shows an IPv6 address | A rule for IPv6 |
| The rule was changed, and not activated or saved | Compare the running and the stored configuration | Activate, save |

## B. It works, and it should not

| Cause | How to find it |
|---|---|
| A wide rule above | Test of the firewall with exactly this packet |
| An existing connection survives the new denial | Begin a new one |
| A second way around the firewall: Wi-Fi, VPN, a machine with two cards | Trace it from the place where it works |
| In the cloud, a **second** group is attached, and permissions add up | List all groups of this machine |
| IPv6 | Test with `curl -6` |

## C. It works sometimes

| Rhythm | Cause |
|---|---|
| Each second try | Two targets behind one name, and the rule has only one of them |
| After some quiet minutes it is dead | The firewall forgets the connection. Keep-alive in the program |
| At high load | The table of connections is full. See `network-troubleshooting` |
| Since this morning | The target has a new address. Rules by address for a service in the cloud break like this |
| Only large transfers fail | ICMP is blocked completely, and the size of the packets cannot be found out |

## D. "I have locked myself out"

1. Wait. If the timer was set, the old state comes back in some minutes.
2. Second way in: console, management card, the page of the cloud provider, a person at the place.
3. Many cloud providers can run a command on the machine without the network.
4. A restart helps only if the new rules were not saved.
5. Afterwards: add the timer to the checklist. It happens to everybody once.

## E. Special cases that cost hours

- **FTP and SIP** write addresses inside the packets. The firewall needs a helper, and with encryption it cannot help. Better: SFTP instead of FTP.
- **ICMP:** do not block all of it. "Fragmentation needed", "packet too big", "time exceeded" and "unreachable" are needed. IPv6 does not work without ICMPv6.
- **DNS** needs UDP **and** TCP 53.
- **Windows:** the profile "public" is active when the network is not recognized. Then other rules apply than you think.
- **Docker** writes its own rules in iptables. A published port can be open, although `ufw` says it is closed. Publish it only on `127.0.0.1`, or use the chain `DOCKER-USER`.
- **Kubernetes:** rules on the node are changed by the cluster. Use network policies.

## F. The rule base itself

| Sign | What now |
|---|---|
| Nobody dares to delete anything | Switch off instead of deleting, with a date. Most calls never come |
| The same object has five names | One name for each thing. Clean it up while you touch the rule anyway |
| Groups inside groups inside groups | Look at the **complete** list of addresses. Somebody has put a whole network into it |
| 40 rules for one application | One group for the application, two rules |
| Rules were changed by hand, and git knows nothing | Compare each night, and report |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

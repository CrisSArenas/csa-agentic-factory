# Decisions for network automation

## What first?

| Step | Effort | Use |
|---|---|---|
| Backup each night, with history | Days | Very high. Restore, and "what changed yesterday?" |
| Check against rules | Days | High. Finds holes that are open for years |
| Collect facts: versions, neighbors, free ports | Days | High. Pictures and lists without typing |
| The same changes everywhere: time, logs, passwords | Weeks | High |
| New sites from a template | Weeks to months | High, if you have many sites |
| Everything from the source of truth | Months to years | High, and only with a team that wants it |

Stop after each row if the next one does not pay. Ten switches do not need the last one.

## Which tool?

| Tool | Good | Know |
|---|---|---|
| Oxidized, RANCID | Backup on the first day | Only reads |
| **Ansible** | Many makers, easy to read, no program on the device | Slow with thousands. Logic in YAML gets ugly |
| Nornir, NAPALM | Python, fast, real logic and tests | You need people who write Python |
| Terraform, OpenTofu | Cloud networks, and some firewalls | Keeps its own state. Not for classic switches |
| Controller of the maker | Good for its own devices | You are bound to it. Ask how you get your data out |
| Batfish | Questions offline: who can reach whom after this change? | Does not know all makers equally well |

A small team: Oxidized, the check script, and Ansible. That is enough for a long time.

## How to talk to the device?

| Way | Take it when |
|---|---|
| NETCONF or RESTCONF with data models | The device can do it. Complete changes, with check and way back |
| The API of the maker | The same |
| Commands over SSH | Old devices. You must understand text, and errors look like normal answers |
| SNMP | For reading numbers. Version 3. Not for changes |
| Streaming telemetry | Many numbers, each second |

With commands: after each one, check if the device complained. `% Invalid input` is not an error for your program, unless you tell it.

## Where is the truth?

| Thing | The truth lives in |
|---|---|
| Devices, racks, cables, addresses, VLANs | Source of truth (NetBox or files) |
| The wanted configuration | Made from it, in git |
| What is running now | The device. Compared each night |
| Firewall rules | Files in git, with owner and date |
| Secrets | Secret store. Only the **name** is in git |

For each thing exactly one place. If the same VLAN number is typed in two, it will differ.

## Replace or add?

| | Complete replacement | Only adding lines |
|---|---|---|
| Removes old things | Yes | No |
| Danger | Something that is not in the template disappears | The device collects old things |
| Needs | A device that can compare and go back | Nothing |
| Take it | As the goal, part by part | For old devices. And look at the differences each month |

## How large is a wave?

Ask: what is the largest damage that I can repair before people notice? One device. Then one that is used, but not important. Then 5, one site, and the rest in groups. Between the waves: at least as long as the slowest sign needs. Some faults appear after the lease of DHCP or the lifetime of a key.

Never both parts of a redundant pair in the same wave.

## What does the check before and after look at?

| Before and after | Alarm if |
|---|---|
| Neighbors (OSPF, BGP, LLDP) | One is missing |
| Number of routes for each neighbor | More than 10% different |
| Ports that are up | Fewer than before |
| Spanning tree: root | Another one |
| Errors on uplinks | They rise |
| A real test from a real place | It fails |

## Checked

Checked on 2027-01-01: [Ansible for networks](https://docs.ansible.com/projects/ansible/latest/network/getting_started/index.html), [NETCONF](https://www.rfc-editor.org/rfc/rfc6241), [RESTCONF](https://www.rfc-editor.org/rfc/rfc8040), [NAPALM](https://napalm.readthedocs.io/), [NetBox](https://netboxlabs.com/docs/netbox/), [Batfish](https://batfish.readthedocs.io/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

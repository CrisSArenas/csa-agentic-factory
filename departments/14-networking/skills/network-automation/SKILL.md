---
name: network-automation
description: "Brings network configuration into git, with backups, checks, templates and safe rollouts for switches, routers and firewalls of any maker. Use when device configs are changed by hand, differ between sites or have no backup, for Ansible, NAPALM, Nornir, NETCONF, NetBox or Terraform with network devices, or when a change must reach many devices without an outage."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Network automation

Automation makes a good change on 200 devices in ten minutes. It also makes a **bad** change on 200 devices in ten minutes. So the order is fixed: first read, then compare, then check, and write at the very end. The first two steps alone are worth more than most companies expect.

## When to use

- No backup of the configurations, or nobody knows who changed what
- The same setting must be equal everywhere
- A change for many devices
- A source of truth for addresses, devices, VLANs
- Not for the content of the change. Use `routing`, `switching` or `firewall-rules`

## Safety first

| Free to do | Needs a yes, a time window and a way back |
|---|---|
| Reading configurations and states with a **reading** account | Every writing. Also on a single device |
| Running the checks on files | A new account or key on the devices |

- Configurations contain secrets: shared words, password hashes, SNMP. Remove them **before** they enter git. The repository stays private anyway.
- The automation has its own account, with few rights, and its key lies in a secret store.
- Never use text from a device or a ticket as a command without a check.

## Steps

### 1. Read and store, each night

One file for each device, in git. No tool of your own is needed: Oxidized, RANCID, or Ansible can do it. After a week you have a history. The first strange difference will come sooner than you think.

An alarm if a device could **not** be read. A missing backup is otherwise noticed on the day of the fire.

### 2. Compare with the rules

Write down what must be true for all, as a small file. Then:

```
python scripts/config_check.py rules.json configs/
```

It reads text files only, and shows for each device what is missing, what is forbidden and is there, and which interfaces break a rule. For example: each access port has BPDU guard, no Telnet, two time servers.

Start with five rules that everybody agrees on. 200 rules with 3,000 findings will be read by nobody.

### 3. Repair the differences by hand first

Yes, by hand. You learn why they exist. Some are mistakes, and some are a special case that nobody wrote down. Write these down now.

### 4. One source of truth

Devices, places, addresses, VLANs, and who is connected to whom: in one place that programs can read (NetBox, or files in git). The configuration is **made** from it. So the truth is there, and not in the device.

### 5. Templates, for a small part

Not the complete configuration at once. Take the part that is the same everywhere: time, logs, login, SNMP, banners. Then VLANs and access ports. Routing and firewalls at the end.

### 6. Check before it goes out

In this order, in the build: does the file have the right form? Do the rules of step 2 pass on the **result**? What is the difference to now, for each device, readable? Then a person looks. For routing and rules: simulate it offline (Batfish) or in a lab with virtual devices.

### 7. Roll out in waves

```
1 device in the lab -> 1 unimportant one -> 5 -> one site -> the rest
```

Before and after each wave: neighbors, number of routes, errors, and a real test. Is anything worse? Then stop **automatically**. With the timer of the device (`commit confirmed`), it goes back by itself if your program loses contact.

### 8. Close the way by hand

When a part is under automation, changes by hand are overwritten, and everybody knows it. For the emergency at night, by hand is allowed. In the morning it goes into git, or it disappears.

## Done when

- Each device has a file from last night, without secrets
- The rules pass, or the exception has a name and a date
- A change for ten devices goes: request, check, review, waves, proof
- One restore of a device from git was tried, with a stopwatch

## Common mistakes

- Beginning with writing. Begin with reading.
- Building your own system for a year, when a ready tool would have backed up everything on Friday.
- Sending lines that only **add**. Old things stay forever. Compare the complete state.
- All sites in the first wave.
- The one person who wrote it leaves. Simple code, and a second person from the start.
- Automation that needs the network in order to repair the network.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Tools, ways to talk to devices, what to do first |
| [references/failures.md](references/failures.md) | A run failed, half of the devices are changed |
| [references/example.md](references/example.md) | From nothing to waves, in eight weeks |
| `scripts/config_check.py` | Check stored configurations against rules |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

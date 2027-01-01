---
name: network-security-review
description: "Reviews the defenses of a network read-only: what is reachable from outside, edge devices, segmentation, remote access, lateral movement, outgoing traffic, Wi-Fi, factory and device networks, DNS and monitoring with Zeek or Suricata. Use for a network security audit, 'can ransomware spread here', flat networks, VPN or firewall exposure, segmentation projects, or proof that one zone cannot reach another."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Network security review

The old picture was a castle with a wall. Today, somebody is inside each year: a laptop, a supplier, a camera. So the question is not only "can they come in?", but: **one computer is taken over. What can it reach?** In many companies the answer is: everything. And this decides if the next morning is annoying, or the end.

## When to use

- "Is our network safe?" An audit, an insurance
- Everything is in one net
- After ransomware somewhere else: "could this happen here?"
- Remote access, suppliers, machines in halls
- Proof that two zones are apart
- Planning zones: `network-design`. Cleaning rules: `firewall-rules`. An attack: `security-incident`

## Safety first

| Free to do | Needs a yes, in writing |
|---|---|
| Reading configurations, flows, rules | **Scans**, also slow ones. Time, addresses, telephone number |
| Looking at public lists for your own addresses | Scans in halls, hospitals, with medical or control devices: mostly never active |

Old controllers and medical devices can stop from one scan. There: only listen. Each scan: own networks only, and `SCOPE.md`.

## Steps

### 1. What may never happen?

Three sentences from the owner: "The press stops", "the files of patients are gone". From there backwards.

### 2. From outside

All addresses and names of the company, also of bought companies. What answers? For each: who needs it, which version, login with a second factor? Special look: **VPN, firewalls, mail gateways, remote desktop, file transfer**. These devices are the most frequent door of the last years. Updates within days, administration never from the internet.

### 3. One laptop is taken

From a normal place at a desk (with permission): which servers, which ports, which other laptops? The list should be short. Most important: laptop to laptop **nothing**.

### 4. One server is taken

What can the web server reach? Only its database. Can it go out to the internet? Why?

### 5. Where the keys lie

Domain controllers, backup, virtualization, administration, network devices. Who may even open a connection to them? Only from a few administration computers.

### 6. Going out

Servers: only to a list. Laptops: over DNS and proxy that one can see. Files to unknown storage services?

### 7. Side ways

Guest Wi-Fi, printers, cameras, door systems, heating, supplier with an own router, a mobile stick, test line, the cable in the meeting room. Each one: own zone, no way in.

### 8. Halls and devices

Own zone, one way over a jump computer with a recording. Nothing direct from the internet. List of what there is, made by listening.

### 9. Would one see it?

DNS, flows, firewall: allowed ones too. A sensor at the crossings (Zeek, Suricata). Bait in each zone: an address on which nobody has business.

### 10. Prove zones, and don't believe them

From zone A, try to reach zone B: a table with expected and real. Both directions, IPv6 too. `network-troubleshooting`, netcheck.

### 11. Report

"From X one reaches Y in N steps." Five to ten of them. Which single cut stops most?

## Done when

- Everything that is reachable from outside has an owner and a reason
- The table of zones was tried, with date
- The answer to "one laptop is taken" is written in one sentence
- Most important cuts are done, or have a date

## Common mistakes

- Drawing of 2019 instead of looking.
- A project for "micro-segmentation" with 400 zones. Begin with four.
- The backup server in the same net as everything.
- Supplier access "only for the installation", since three years.
- IPv6 forgotten.
- Scanning the hall at noon.

## Files

| Open | When |
|---|---|
| [references/checks.md](references/checks.md) | Questions and reading commands, zone by zone |
| [references/segmentation.md](references/segmentation.md) | The first four zones, and how to get there |
| [references/failures.md](references/failures.md) | What breaks, and what only looks safe |
| [references/example.md](references/example.md) | One laptop in accounting |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

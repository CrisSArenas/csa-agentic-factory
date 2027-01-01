# Hardening decisions

## What brings how much?

| Measure | Effect | Effort |
|---|---|---|
| Updates by themselves | Very high | Low |
| No password login, second factor in front | Very high | Low |
| Remove services that nobody needs | High | Low |
| Administration not reachable from the internet | Very high | Middle |
| Own user and box for each service | High, **after** a break-in | Middle |
| Outgoing traffic closed | High, after a break-in | Middle |
| Logs on another machine, with few good alerts | High. Otherwise you don't even know | Middle |
| SELinux or AppArmor | High for services with a profile | Low, if you leave it on |
| Kernel settings from a checklist | Small, mostly already default | Low |
| SSH on another port | Almost none | Low |
| `fail2ban` | Small, if passwords are off. The server can do it by itself today (`PerSourcePenalties`) | Low |

Begin at the top. Most teams begin at the bottom, because it is the nicest to tick off.

## How do people get in?

| Way | Good for | Know |
|---|---|---|
| Session service of the cloud (Session Manager, IAP, Bastion) | Servers in the cloud | No open port, no keys, everything recorded |
| Access by identity (`vpn-zero-trust`) | Mixed places | Login with the company account |
| **SSH certificates** | Many servers, many people | They live for hours. Nobody has to remove old keys |
| SSH keys in `authorized_keys` | Few servers | Who removes the key of a person who left, on all machines? Only with code |
| Nobody, normally | The goal: changes come through code, logs are central | For emergencies, a way that sends an alarm |

## Which baseline?

| | When |
|---|---|
| CIS Benchmark, level 1 | The normal case. Sensible, hardly breaks anything |
| CIS, level 2 | High needs. Breaks more |
| STIG | Demanded by authorities, or their suppliers |
| The guide of your distribution | A good and short start |

A baseline is a list of questions. "98% fulfilled" and a web program full of holes is possible.

## One box for a service: how far?

| Level | Settings | Breaks |
|---|---|---|
| 1 | Own user, `NoNewPrivileges`, `PrivateTmp`, `ProtectSystem=full`, `ProtectHome` | Almost nothing |
| 2 | `ProtectSystem=strict` with `ReadWritePaths`, empty `CapabilityBoundingSet`, `PrivateDevices` | Programs that write where they should not |
| 3 | `SystemCallFilter`, `RestrictAddressFamilies`, `MemoryDenyWriteExecute`, `IPAddressDeny=any` with exceptions | Java and JavaScript need memory that is written and executed: leave this one out there |

Levels 1 and 2 for everything that talks to the internet.

## Encryption of the disk

Protects when somebody carries away the disk or the machine. Not against somebody who breaks into the **running** system. In the cloud: switch it on, it costs nothing. In a cellar with laptops and small servers: yes, and think about who types the password after a power cut.

## Does it belong to the internet at all?

Before you harden it: can a CDN, a proxy or a tunnel stand in front of it? Then only these may reach it. What cannot be reached does not have to be defended.

## Anti-virus on Linux?

On file and mail servers for others: yes. Otherwise, a tool that watches **behavior** (new processes, strange connections) brings more. But it runs with the highest rights, and has caused outages itself. Roll out its updates in waves too.

## Checked

Checked on 2027-01-01: [settings of the SSH server](https://man.openbsd.org/sshd_config), [protection in systemd](https://man7.org/linux/man-pages/man5/systemd.exec.5.html), [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks). The judgement of effect is our own.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

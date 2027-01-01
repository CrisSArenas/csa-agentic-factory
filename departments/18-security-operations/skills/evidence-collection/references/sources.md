# Where is what?

Prepare the tools **before**: a clean USB disk or a storage, tried, with the versions written down.

## Memory

| | |
|---|---|
| Virtual machine | Snapshot **with** memory at the host. The cleanest way: nothing runs inside |
| Windows | WinPmem, DumpIt or the tool of your EDR |
| Linux | AVML, LiME |
| Reading | Volatility 3 |

Size = memory of the machine. Contains passwords and keys.

## Windows

| Question | Source |
|---|---|
| Who logged in? | Security: 4624, 4625, 4648, 4672. Remote: `TerminalServices-LocalSessionManager` 21, 24, 25 |
| What ran? | 4688 (if switched on, with command line), Sysmon 1, Prefetch, Amcache |
| PowerShell | `PowerShell/Operational` 4104 |
| Tasks, services | 4698, System 7045 |
| Files | `$MFT`, `$UsnJrnl` |
| Was the log cleared? | 1102, 104 |

A collector takes all of this in minutes: KAPE, Velociraptor, CyLR.

## Linux

```
# to another machine, not to this disk
ps auxwwef; ss -tunap; lsof -nP; w; last -Faiw; lsmod; systemctl list-timers --all
```

Plus: `/var/log`, journal (`journalctl -o export`), `/etc`, crontabs, `authorized_keys`, history of the shells, `/tmp`, `/dev/shm`, and `/proc/PID/exe` of strange processes (also if the file was deleted). UAC (Unix-like Artifacts Collector) does it in one go.

## Disk

Cloud: snapshot, and share it with the account for evidence. Hardware: write blocker, image (`ewfacquire`, FTK Imager, `dd` with a checksum). SSDs delete in the background: power off after the image was planned, or image at once.

## Cloud

| | Look at | Kept by default |
|---|---|---|
| AWS | CloudTrail, VPC flow logs, GuardDuty, S3 access | 90 days in the history. Data accesses: only if switched on |
| Azure | Activity log, resource logs | 90 days. Resource logs: only if switched on |
| Entra | Sign-ins (also the non-interactive ones!), audit | 7 or 30 days, by license |
| Google Cloud | Audit logs | Administration 400 days, others 30 |
| Microsoft 365 | Unified audit log | 180 days or more, by license |
| Google Workspace | Reports | Mostly 6 months |
| GitHub | Audit log | 180 days, git events 7 |

These are typical values. Look up yours today.

## Mail

Complete message with header (`.eml`), not forwarded. Rules, delegates, consent of apps, search for the same message in all mailboxes.

## Containers

They are gone first. `docker export`, `docker logs`, `docker inspect`, image by digest. Kubernetes: take the label away, so that the pod is no longer replaced and gets no traffic, `kubectl debug`, audit log of the cluster, node snapshot.

## Network

Flow logs, firewall, proxy, DNS questions, VPN. A recording (`tcpdump`) only shows the future: start it, if the attacker is still there.

## People

What did you see, when, what did you do? Ask on the same day, kindly. Write it down word by word.

## Checked

Checked on 2027-01-01: [guide for forensics (NIST SP 800-86)](https://csrc.nist.gov/pubs/sp/800/86/final), [order of collecting (RFC 3227)](https://www.rfc-editor.org/rfc/rfc3227), [Velociraptor](https://docs.velociraptor.app/), [Volatility 3](https://volatility3.readthedocs.io/en/latest/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

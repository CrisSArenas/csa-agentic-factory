# What to switch on

Times and licenses change. Look up yours, and write the date beside it.

## Login service and mail

| | Switch on | Know |
|---|---|---|
| Entra ID | Diagnostic settings: interactive, **non-interactive**, service principal and managed identity sign-ins, audit, risk | In the portal only 7 or 30 days. Without sending on, it is gone |
| Microsoft 365 | Unified audit (look if it is really on), mailbox audit with `MailItemsAccessed` | Kept 180 days or longer, by license |
| Google Workspace | Reports to BigQuery or by API | Mostly 6 months |
| Okta and others | System log by API or stream | 90 days |
| Active Directory | Advanced audit policy on **domain controllers**: 4624, 4625, 4768, 4769, 4771, 4776, 4720 to 4738, 4662 for replication, 5136 changes | The default is too little |

## Cloud

| | On by itself | You switch on |
|---|---|---|
| AWS | History of 90 days | Trail for the organization into the log account, data accesses for sensitive storage, VPC flow logs, GuardDuty |
| Azure | Activity log 90 days | Resource logs: Key Vault, storage, databases, firewall |
| Google Cloud | Administration, 400 days | Data accesses for sensitive projects, flow logs |
| Kubernetes | Nothing or little | Audit log of the API. At least: secrets, `exec`, rights |
| GitHub, GitLab | Audit log | Send it on. Git events only some days |

## Windows

| | |
|---|---|
| Program starts (4688) with command line | Or Sysmon, or the EDR |
| PowerShell: script blocks (4104) | Shows what a script really did, also if it was hidden |
| New services (7045), tasks (4698) | A favorite way to stay after a restart |
| Login with kind and address | 4624 and 4625. Kind 10 is remote desktop, 3 is the network |
| Size of the security log | 1 GB and more. The default is full after hours |

Sent on by: agent, or Windows Event Forwarding.

## Linux

`journald` kept on disk, `sshd`, `sudo`. `auditd` or the EDR for: programs that run, changes at `/etc/passwd`, `/etc/sudoers`, `authorized_keys`, timers. Few rules: each `execve` on a busy server is much.

## Network

| | |
|---|---|
| DNS questions with the asking machine | Very much value for its size |
| VPN and remote access: login, address, device | Two countries within an hour |
| Firewall: **allowed** outgoing ones from servers, changes of rules | Refused ones from the internet: mostly noise |
| Proxy: address, program, amount | Large amounts to a new address |
| Firewalls, VPN and mail devices themselves: administration, updates, restarts | Often attacked, often without any log |

## Applications that you buy

Ask **before** buying: audit log, which events, by API, how long, in which license? "Only in the Enterprise plan" is part of the price.

## Checked

Checked on 2027-01-01: [events to watch in Active Directory (Microsoft)](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/appendix-l--events-to-monitor), [planning of logs (NIST SP 800-92, draft of revision 1)](https://csrc.nist.gov/pubs/sp/800/92/r1/ipd), [CIS Controls 8.1](https://www.cisecurity.org/controls/v8-1), [Elastic Common Schema](https://www.elastic.co/docs/reference/ecs), [OCSF](https://ocsf.io/).

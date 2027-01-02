# 18 Security operations

Finding attackers, answering them, and making the next time harder for them. All of it for defense, on your own systems.

**Something is happening right now?** `security-incident`. Save first, look, then cut everything at the same moment. If files are being encrypted: cut the network at once, and leave the power on.

| You want to | Use |
|---|---|
| Answer an attack, or a suspicion | `security-incident` |
| Save traces before they are gone | `evidence-collection` |
| Write rules that ring rightly | `detection-rules` |
| Search for what no rule has found | `threat-hunting` |
| Decide what is logged, and for how long | `security-logging` |
| Bring logs and alarms together, with people | `siem-setup` |
| Protect logins, sessions, accounts | `identity-security` |
| Look at a cloud with the eyes of an attacker | `cloud-security-review` |
| Know what one taken computer can reach | `network-security-review` |
| Turn 14,000 findings into 30 | `vulnerability-management` |
| Show auditors and customers the truth, once for all | `compliance-mapping` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the security-incident skill. We see WHAT, since TIME. Change nothing, and tell me what to save first.

> Use the vulnerability-management skill. Here is a report with 14,000 lines. What must be done this week?

> Use the identity-security skill. We have a second factor for everyone. What is the weakest way in?

> Use the compliance-mapping skill. A customer demands WHICH STANDARD until WHEN. Show me first what we already do.

## The agents

| Agent | Job |
|---|---|
| `soc-lead` | Leads security operations: takes in every sign of an attack, decides how serious it is, leads the response, and splits work between detection, hunting, forensics, identity, cloud, network, vulnerabilities and compliance. |
| `cloud-security-specialist` | Reviews AWS, Azure and Google Cloud for ways an attacker could really take, and helps to contain incidents there. |
| `compliance-specialist` | Maps security requirements to one short list of real measures with owners and evidence, and prepares audits and customer answers honestly. |
| `detection-engineer` | Writes, tests and maintains detection rules that find attacker behavior with few false alarms. |
| `forensics-specialist` | Secures and reads digital traces so that they can be trusted: memory, disks, cloud and login logs, mailboxes, containers, checksums, chain of custody and one timeline in UTC. |
| `identity-security-specialist` | Protects company logins: phishing-resistant sign-in, side doors, sessions, access rules, admins, help desk resets, consented apps, service and AI agent identities, joiners and leavers. |
| `network-security-specialist` | Reviews network defenses by asking what one taken computer could reach, plans the first useful zones and proves them, and helps to contain attackers on the network. |
| `threat-hunter` | Searches logs for attackers that no rule has found, with a clear theory, an end time and proof for every leftover. |
| `vulnerability-manager` | Turns scanner output into a short ranked list, gets it repaired on time and proves it. |

Holes in your own code: [06 Cybersecurity](../06-cybersecurity/README.md). Planned trial attacks: [07 Pentest](../07-pentest/README.md). AI systems: [05 AI security](../05-ai-security/README.md).

## Scripts

Plain Python without extra packages. They read files, and send nothing:

| Script | Question |
|---|---|
| `evidence_log.py` | Was anything changed since it was collected? |
| `vuln_rank.py` | Which of these findings must be repaired now? |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `MEASURES.csv` | `compliance-mapping` |
| `RULE-PAGE.md` | `detection-rules` |
| `INCIDENT-LOG.md` | `security-incident` |
| `HUNT.md` | `threat-hunting` |
| `findings.csv` | `vulnerability-management` |

## Install only this department

In Claude Code:

```
/plugin install csa-security-operations --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

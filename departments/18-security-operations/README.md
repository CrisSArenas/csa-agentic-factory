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
| Turn 14,000 finds into 30 | `vulnerability-management` |
| Show auditors and customers the truth, once for all | `compliance-mapping` |

Agents: `soc-lead`, `detection-engineer`, `threat-hunter`, `forensics-specialist`, `identity-security-specialist`, `cloud-security-specialist`, `network-security-specialist`, `vulnerability-manager`, `compliance-specialist`.

Holes in your own code: [06 Cybersecurity](../06-cybersecurity/README.md). Planned trial attacks: [07 Pentest](../07-pentest/README.md). AI systems: [05 AI security](../05-ai-security/README.md).

## Scripts

Plain Python without extra packages. They read files, and send nothing:

| Script | Question |
|---|---|
| `evidence_log.py` | Was anything changed since it was collected? |
| `vuln_rank.py` | Which of these finds must be repaired now? |

## Install only this department

In Claude Code:

```
/plugin install csa-security-operations --marketplace CrisSArenas/csa-agentic-factory
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

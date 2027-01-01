# Playbook: ready for production

**Result:** a service can meet real users: it can be watched, restored, loaded and taken back.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | What may never happen, and how good must it be? | `slo-design`, `slo-engineer` | Two or three goals, agreed with the owner |
| 2 | Who could attack it, and how? | `threat-model` | The most harmful ways have a protection |
| 3 | Rights, network and secrets | `cloud-identity`, `firewall-rules`, `secret-sweep` | Only what is needed is open |
| 4 | Numbers, logs and alerts | `observability`, `monitoring-stack` | A made failure is noticed in minutes |
| 5 | Backups | `backup-and-restore` | Something was really restored |
| 6 | How much can it take? | `capacity-planning`, `performance` | The limit is known, in a test system |
| 7 | Break it on purpose | `failure-testing` | It fails in the way that was planned |
| 8 | Who gets up at night? | `on-call` | Every alert has a first step |
| 9 | Going out in steps | `rollout` | The way back was tried |
| 10 | **Ask:** open it for users? | owner | Yes |
| 11 | After two weeks | `learn` | Useless alerts are deleted |

**Small service?** Use steps 1, 4, 5, 9 and 10. Never leave out step 5.

**Stop and ask when** a backup cannot be restored, or when nobody wants to be on duty.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

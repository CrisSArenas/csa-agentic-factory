# 06 Cybersecurity

Finds and fixes security problems in code you own, with proof.

| You want to | Use |
|---|---|
| Know the risks | `threat-model` |
| Review the whole code | `security-audit` |
| Review one change | `security-diff` |
| Check packages | `dependency-risk` |
| Find leaked keys | `secret-sweep` |
| Check build automation | `pipeline-audit` |
| Find similar bugs | `variant-hunt` |
| Prove a fix | `prove-patch` |

Agents: `cybersecurity-lead`, `threat-modeler`, `code-auditor`, `dependency-auditor`, `secrets-hunter`, `patch-prover`.

## Install only this department

In Claude Code:

```
/plugin install csa-cybersecurity --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

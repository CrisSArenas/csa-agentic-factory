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

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the threat-model skill for this project. One hour, one picture, ten sentences.

> Use the security-diff skill for this branch. What can someone do now that they could not do yesterday?

> Use the secret-sweep skill. This repository becomes public next week.

> Use the dependency-risk skill. The audit shows 140 entries. Which ones matter here?

## The agents

| Agent | Job |
|---|---|
| `cybersecurity-lead` | Plans and tracks security work on code the owner controls: goals from the threat model, units with real coverage, finders kept apart from confirmers, and an honest verdict with what no one looked at. |
| `code-auditor` | Reads code line by line for real, reachable weaknesses: follows outside data to its effect, finds checks that are missing, proves each finding harmlessly and states what was read. |
| `dependency-auditor` | Judges third-party code: checks new packages for need, real identity and install behavior, sorts audit results by what is truly reachable, plans safe updates and reacts to hijacked packages. |
| `patch-prover` | Independently proves that a security fix works: test red before and green after, red again without the fix, other ways to the same place, normal use intact, the same flaw elsewhere, traces of use and a careful release. |
| `secrets-hunter` | Finds exposed keys, passwords and tokens in code, history, logs, images, packages and chats without printing them, then drives the right order: replace, check for misuse, remove, prevent. |
| `threat-modeler` | Draws how a system really works, marks where trust changes, names realistic attackers and finds the few risks that matter, each with protection, owner and test. |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `THREAT-MODEL.md` | `threat-model` |

## Install only this department

In Claude Code:

```
/plugin install csa-cybersecurity --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

---
name: threat-model
description: "Finds the most important ways a system could be attacked and what protects it. Use when designing something new, before an audit, or when access, data or money is involved."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Threat model

## When to use

- New systems and features with accounts, data, files or payments.
- Before the `security-audit` skill.

## Steps

1. Write what you protect: data, money, accounts, uptime, trust.
2. Draw the parts and mark every border where trust changes.
3. List who could attack, and what they can already do.
4. Walk over each border with the six questions.
5. Write each risk as: who, does what, through which way, with what harm.
6. Write the protection that exists, with its file. If you cannot find it, it does not exist.
7. Choose the top risks. Fix, accept or move each one, with an owner.
8. Save it as `THREAT-MODEL.md`, and update it when the design changes.

## Six questions for each border

| Question | Example |
|---|---|
| Can someone pretend to be another? | A guessed session id |
| Can someone change something? | The price in a request |
| Can someone deny it? | No record of who deleted it |
| Can someone see too much? | Another customer's invoice |
| Can someone stop it? | One huge upload |
| Can someone gain rights? | A normal user calls an admin address |

## Done when

- The owner agrees with the picture and the top risks.
- Each top risk has an owner and a next step.

## Common mistakes

- Copying a general list. Every risk must fit this system.
- Forgetting insiders, backups and support tools.
- Writing it once and never opening it again.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

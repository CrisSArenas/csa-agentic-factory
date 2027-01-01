---
name: security-audit
description: "Reviews a whole codebase you own for real vulnerabilities, with independent checks and honest coverage. Use before a big release, after large changes, or when nobody knows how secure the code is."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Security audit

## When to use

- You own the code or have permission.
- For one change only, use the `security-diff` skill.

## Steps

1. **Map.** Create or update the threat model.
2. **Divide.** List all code files, and group them into units of about 10 to 15. Order them by risk.
3. **Collect leads.** Run the scanners you have for code, packages and secrets. Their results are leads, not findings.
4. **Hunt.** One reviewer for each unit, with the questions below. They write which files they read.
5. **Disprove.** A fresh agent gets each finding without the hunter's reasoning, and tries to prove it wrong.
6. **Sort.** `confirmed`, `needs proof` or `rejected`. Keep the rejected ones with the reason.
7. **Spread.** For each confirmed one, use `variant-hunt`.
8. **Report.** Findings by harm, and a table of what was not reviewed.
9. **Fix and prove** with the `prove-patch` skill.

## Questions for each unit

- Who may call this, and where is it checked?
- Does this object belong to this user?
- Does outside data reach a query, a command, a path, a web address, a template or a parser?
- What happens with huge, repeated, missing or wrong input?
- Are secrets, tokens and random values handled safely?
- What do errors and logs reveal?
- Can two requests at the same moment break a rule?

## Finding

```
Title:       what is wrong, in one line
Status:      confirmed | needs proof | rejected
Severity:    critical | high | medium | low (only if confirmed)
Where:       file and line
Attacker:    who, with which rights
Path:        from the entrance to the harm
Missing:     the check that should be there
Proof:       test, output or exact code path
Against:     what was checked that could disprove it
Fix:         the smallest safe change
```

## Done when

- Each unit is marked as reviewed, partly reviewed or not reviewed.
- Each confirmed finding was checked by a second agent.

## Common mistakes

- One agent reading "the whole repository" in one go.
- A long list of theory without a way in.
- Giving a severity to something unproven.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

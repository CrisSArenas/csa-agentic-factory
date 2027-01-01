---
name: skill-lock
description: "Saves fingerprints of installed skills and warns when one changes. Use after installing skills, and before important or unattended work."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Skill lock

## When to use

- Skills are installed and checked.
- An agent will work alone, or in an automatic build.

## Steps

1. Check the skills first with the `skill-scan` skill.
2. Save the fingerprints: `factory scan .claude/skills --lock`
3. Commit `skills.lock.json`, so that changes to it are visible in a review.
4. Compare before important work: `factory scan .claude/skills --verify`
5. If something changed, read the difference before continuing.
6. If you wanted the change, scan again and save the new fingerprints.
7. Add the compare step to your automatic checks.

## Results

| Exit code | Meaning |
|---|---|
| 0 | All the same |
| 1 | Something changed, is new or is missing |
| 2 | The comparison did not run |

## Done when

- The lock file is committed.
- You changed one letter in a copy and saw the warning.

## Common mistakes

- Saving new fingerprints automatically after each change. Then it protects nothing.
- Locking before checking.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

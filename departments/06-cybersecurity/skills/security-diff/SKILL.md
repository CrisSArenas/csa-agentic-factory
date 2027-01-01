---
name: security-diff
description: "Reviews one change for security problems it adds or exposes. Use before merging changes to login, rights, data, files, payments, packages or build settings."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Security diff

## When to use

- A pull request or a local change is ready.

## Steps

1. Compare with the right starting point. Read the full files, not only the changed lines.
2. Say what the change allows that was not possible before.
3. Look at what was removed. A deleted check is easy to miss.
4. Follow new outside data to where it is used.
5. Find who else calls the changed code.
6. Check new packages, build files, settings and rights.
7. For each finding say: new, or old but now reachable.
8. Ask a second agent to disprove anything that would block the merge.

## Look twice when you see

- A check moved, renamed or wrapped in a condition
- A new public address, or a new way to upload
- Raw HTML, raw SQL, shell commands or file paths
- Errors that are now ignored
- Tests removed or skipped
- New rights in a build file

## Verdict

| Result | Meaning |
|---|---|
| Pass | Reviewed completely, nothing that blocks |
| Block | A confirmed high or critical problem |
| Not complete | Parts were not reviewed. Name them |

## Done when

- The verdict names which files were read.
- Each blocking finding has a line, a way in and a fix.

## Common mistakes

- Passing a change because it is small.
- Using rules that the change itself has modified. Take them from the main branch.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

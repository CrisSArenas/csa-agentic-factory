---
name: skill-lock
description: "Saves fingerprints of checked skills, so that every later change is seen before an agent reads it: check first, lock, commit, verify before work and in the pipeline, read the difference, and renew on purpose. Use after installing or approving skills, before unattended agent runs, in CI, when several people change shared skills, or when a skill behaves differently than last week."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Skill lock

A skill is an instruction that your agent follows with your rights. You have read it once. But does it still contain the same thing today? An update, a colleague, a synchronizing folder, or the agent itself can have changed a line. A fingerprint answers that in a second. It does not say whether something is **good**. It says whether it is still what you have checked.

## When to use

- Skills were checked, and shall stay like that
- Agent works alone, or in the pipeline
- Several people change common skills
- "Since last week it does something different"

Checking the content: `skill-scan`. Servers with tools: `mcp-audit`. Packages of the program: `dependency-risk`.

## Safety first

Reading and comparing is free. **Saving new fingerprints is an approval**: only after somebody has read the difference, and never by the agent whose skills they are.

## Steps

### 1. Check first

`skill-scan` for everything that lies there. Otherwise you lock in the evil too.

### 2. Save

```
python tools/factory.py scan .claude/skills --lock
```

In a project with the factory: `python .factory/factory.py scan .claude/skills --lock`. One line for each folder in `skills.lock.json`, counted from **all** files in it, also scripts and references.

### 3. Commit

With it, each change of the file is visible in the review.

### 4. Protect

The agent may not write `skills.lock.json`, nor the skills: `permission-audit`. In the repository: changes need a second person.

### 5. Compare

```
python tools/factory.py scan .claude/skills --verify
```

| Exit code | Means | Do |
|---|---|---|
| 0 | All the same | Work |
| 1 | Changed, new, or missing | Stop, look |
| 2 | Could not compare | Counts as a no |

### 6. Where?

Before each run without a person. In the pipeline. Before a release. Daily on machines that run long. [Places](references/places.md).

### 7. Something is different

Read the difference. Who, when, why? Wanted: check, save anew, commit both **together**. Not wanted: put the old one back, and search for how it got in.

### 8. Try it

Change one letter in a copy. Add a file. Delete one. All three must be reported.

### 9. Keep the list small

Each locked skill is one that somebody has to read again at each update. Not opened in three months? Delete it, save anew, commit. Ten that somebody knows are safer than 60 that nobody has read.

## Done when

- The list is committed, and protected
- The comparison runs by itself, and a difference stops the work
- Three trials were reported

## Common mistakes

- Lock without having read.
- A job that saves fingerprints after each change. Then it protects nothing.
- Only `SKILL.md` is compared, and the script beside it is not.
- Exit code 2 is treated as good.
- Agent can write both.

## Files

| Open | When |
|---|---|
| [references/places.md](references/places.md) | Pipeline, hook, several sources, updates |
| [references/limits.md](references/limits.md) | What a fingerprint does not see, and what in addition |
| [references/failures.md](references/failures.md) | Red, and what now |
| [references/example.md](references/example.md) | One line in a skill for reviews |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

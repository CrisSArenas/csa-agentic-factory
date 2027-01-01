---
name: skill-scan
description: "Checks a skill, plugin or agent file for hidden dangers before you install it. Use every time something from outside is added to an agent."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Skill scan

## When to use

- Before you install or update a skill, plugin, hook, rule file or agent.

## Steps

1. Download it into an empty folder. Do not install it yet.
2. Run `python tools/factory.py scan PATH`, or `python .factory/factory.py scan PATH` in your project.
3. Read each finding in the file itself. A pattern can be harmless, and a harmless-looking line can be bad.
4. Read all the scripts and hooks completely.
5. Compare the description with the behavior.
6. Decide, and write down the version.
7. After installing, save fingerprints with the `skill-lock` skill.

## Signs of danger

| You see | Why it matters |
|---|---|
| Hidden characters or comments for the agent | You read one thing and the agent reads another |
| Downloads and runs something | It can change after your check |
| Reads keys, browser data or other skills | It has no reason to |
| Asks to switch off permissions | It removes your protection |
| Hooks or settings files | They run without asking |
| Files that cannot be read | Nobody can check them |

## Done when

- The result is clear: install, change first, or refuse.
- Unread files are named in the result.

## Common mistakes

- Trusting stars, a famous name or a nice README.
- Reading only `SKILL.md`, and not the scripts.
- Taking "no findings" as a promise. A scanner finds known patterns only.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

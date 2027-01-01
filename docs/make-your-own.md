# Make your own

You may adapt everything for your own work. When you share a copy, keep the copyright notices, the [license](../LICENSE) and the [NOTICE](../NOTICE) file.

## A new agent

1. Copy the [agent template](../templates/AGENT.md).
2. Save it in `departments/NAME/agents/`.
3. Add it to the table in that department's `AGENTS.md`.
4. Run `python tools/factory.py check --fix`.

## A new skill

1. Use the `write-skill` skill. It starts by looking at where an agent fails without help.
2. Copy the [skill template](../templates/SKILL.md) to `departments/NAME/skills/SKILL-NAME/SKILL.md`.
3. Run `python tools/factory.py check --fix`.

## A new department

1. Copy an existing one and change the number and the name.
2. Change `.claude-plugin/plugin.json` inside it.
3. Add it to `.claude-plugin/marketplace.json`.
4. Run the check.

## Only for your project

Put your own skills in `.claude/skills/` and your agents in `.claude/agents/`. Updates never touch names that are not ours.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

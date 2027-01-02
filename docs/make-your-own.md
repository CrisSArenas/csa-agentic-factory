# Make your own

You may adapt everything for your own work. When you share a copy, keep the copyright notices, the [license](../LICENSE) and the [NOTICE](../NOTICE) file.

## First: do you need it?

| You want | Do |
|---|---|
| A rule that always holds in your project | One line in your `AGENTS.md` |
| Something that must never happen | A check or a setting. Not a sentence |
| A method for a kind of work that an agent does wrong | A skill |
| Someone with a role, limits and an own view | An agent |
| Knowledge to look up | A page, or the `wiki` skill |

Watch three real jobs without it first. What went wrong is what you write down, and nothing else.

## A new skill

1. Use the `write-skill` skill. It starts by looking at where an agent fails without help.
2. Copy the [skill template](../templates/SKILL.md) to `departments/NAME/skills/SKILL-NAME/SKILL.md`.
3. Write the reference pages: at least `failures.md`, `example.md` and one for decisions.
4. Write `evals/cases.json`: at least three requests that should open it, and two that should not.
5. Name it in "Skills to open" of at least one agent. Otherwise no agent will find it.
6. Run `python tools/factory.py check --fix`.

## A new agent

1. Copy the [agent template](../templates/AGENT.md).
2. Save it in `departments/NAME/agents/`.
3. Give it only the tools that it needs, and `Skill`, so that it can open skills. Someone who judges cannot edit.
4. Add it to the table in that department's `AGENTS.md`.
5. Run `python tools/factory.py check --fix`.

## A new department

1. Copy an existing one and change the number and the name.
2. Change `.claude-plugin/plugin.json` inside it.
3. Add it to `.claude-plugin/marketplace.json`.
4. Run the check.

What the check demands, and why, is in [the quality standard](quality-standard.md).

## Only for your project

Put your own skills in `.claude/skills/` and your agents in `.claude/agents/`. The installer updates only the files that came from it, and only if you have not changed them. Your own files are never touched.

| Good first ones | Why |
|---|---|
| "How we release here" | Each company has three steps that no one outside can know |
| "Words of our business" | So that `customer` means the same everywhere |
| "What must never happen here" | Three sentences, used by every review |

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

# Getting started

You need [git](https://git-scm.com), [Python](https://www.python.org/downloads/) 3.11 or newer, and Claude Code or Codex.

## Way 1: as plugins in Claude Code

Write this in Claude Code:

```
/plugin marketplace add CrisSArenas/csa-agentic-factory
/plugin install csa-factory-floor@csa-agentic-factory
/plugin install csa-software@csa-agentic-factory
```

Add more departments the same way. Plugin skills carry the department's name, for example `/csa-factory-floor:start`.

## Way 2: into your project, with the tool

This also installs the board, the loops and the checks.

```
git clone https://github.com/CrisSArenas/csa-agentic-factory
cd csa-agentic-factory
python tools/factory.py install --to PATH/TO/YOUR/PROJECT --departments factory-floor,software,quality
```

| Option | What it does |
|---|---|
| `--departments all` | Installs all 19 |
| `--detect` | Installs only what fits your project |
| `--agent codex` | Installs for Codex |
| `--guard` | Claude Code only: also stops dangerous commands |
| `--force` | Replaces files you have changed |

On Mac and Linux the command may be `python3`.

## First job

1. Open your project and add your test command to `.factory/config.json`:

   ```json
   { "checks": ["npm test"] }
   ```

2. Ask your agent:

   > Use the start skill. I want customers to be able to download their invoices.

3. It chooses the smallest process that fits, asks what it must know, and begins.

## Begin with three skills

You do not have to learn everything. [Find a specialist](find-a-specialist.md) leads you from a question to a skill. These three cover most days:

- `start` finds the right way
- `debugging` finds the real cause
- `review-code` gives a second opinion

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

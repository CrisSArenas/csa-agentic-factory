# Getting started

You need [git](https://git-scm.com), [Python](https://www.python.org/downloads/) 3.11 or newer, and Claude Code or Codex.

## Which way?

| | Plugins | With the tool |
|---|---|---|
| Good for | Trying it, or using single departments in all your projects | One project, with the board, the loops and the checks |
| You get | Skills and agents | The same, plus `.factory/` with the tool, the rules and the board |
| Works with | Claude Code | Claude Code and Codex |
| Python needed | Only for the scripts of some skills | Yes |

## Way 1: as plugins in Claude Code

Write this in Claude Code:

```
/plugin marketplace add CrisSArenas/csa-agentic-factory
/plugin install csa-factory-floor@csa-agentic-factory
/plugin install csa-software@csa-agentic-factory
```

Add more departments the same way. Each [department page](../README.md#the-departments) has its command. Plugin skills carry the name of the plugin, for example `/csa-factory-floor:start`.

## Way 2: into your project, with the tool

```
git clone https://github.com/CrisSArenas/csa-agentic-factory
cd csa-agentic-factory
python tools/factory.py install --to PATH/TO/YOUR/PROJECT
```

It looks at your files and packages, installs the base departments and only the specialists that fit, and tells you what it left out.

| Option | What it does |
|---|---|
| `--departments software,defense` | Installs these departments completely. `all` installs all 20 |
| `--agent codex` | Installs for Codex |
| `--guard` | Claude Code only: also stops dangerous commands |
| `--force` | Replaces files that you have changed |

On Mac and Linux the command may be `python3`.

Then look whether everything is ready:

```
cd PATH/TO/YOUR/PROJECT
python .factory/factory.py doctor
```

Commit the new files (`.claude` or `.agents`, `.factory`, `AGENTS.md`). Agents that work in copies can only see what is committed.

## First job

1. Open your project and add your test command to `.factory/config.json`:

   ```json
   { "checks": ["npm test"] }
   ```

2. Ask your agent:

   > Use the start skill. I want customers to be able to download their invoices.

3. It chooses the smallest process that fits, asks what it must know, and begins.

## Updating

Get the new version, and install again with the same command:

```
git pull
python tools/factory.py install --to PATH/TO/YOUR/PROJECT
```

Files you have changed stay as they are, and the tool lists them. Everything else becomes new. For plugins: `/plugin marketplace update csa-agentic-factory`.

Coming from a version before 3.0? Those did not remember what they installed. If you changed none of the files, run it once with `--force`.

## Where to go next

- [Your first day](first-day.md): six small jobs that show how it works
- [Find a specialist](find-a-specialist.md): from your question to the right skill
- [Solving problems](problem-solving.md): when something does not work

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

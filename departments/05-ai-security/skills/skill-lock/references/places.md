# Where it is compared

## Pipeline

```yaml
name: skills
on:
  pull_request:
    paths: [".claude/**", "skills.lock.json"]
permissions:
  contents: read
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@FULL_COMMIT_ID    # v7. Why a commit and not a tag: skill pipeline-audit
      - run: python .factory/factory.py scan .claude/skills --verify
      - run: python .factory/factory.py scan .claude/skills --fail-on medium
```

First line: is it what was approved? Second one: does it contain something striking? Both are needed.

## Before a run without a person

In the script that starts the agent, **outside** of its reach:

```bash
set -e
python .factory/factory.py scan .claude/skills --verify
exec run-agent "$@"
```

`set -e`: also code 2 stops it.

## On laptops

Before the push, as a hook of the repository. It can be passed by, therefore the pipeline decides. Good for noticing early.

## Several places with skills

| Place | |
|---|---|
| `.claude/skills` of the project | Own list, committed |
| `~/.claude/skills` of the person | `--lock-file ~/skills-home.lock.json` |
| Installed as a plugin | Version fixed, folder of the plugin locked too |
| Common folder of the company | One place, one list, all others take a fixed state of it |

```
python tools/factory.py scan ~/.claude/skills --lock --lock-file ~/skills-home.lock.json
```

What is **not** locked? Rule files, agents, hooks, settings: they steer as well. They belong under the review of the repository, with a second person.

## Update, on purpose

1. Own branch
2. New version into it
3. `git diff`: read all, scripts completely
4. `--verify`: red for exactly the expected ones, and no others
5. `skill-scan`, try it on two jobs
6. `--lock`, commit both together: "Update skill X 1.2 -> 1.3, read by Ana"
7. Second person

Step 4 is the clever one: if one more is red, something else has come along.

## Line endings

On Windows, git can turn line endings. Then everything is different there. Fix it in `.gitattributes`:

```
.claude/skills/** text eol=lf
```

## Who may save?

| Role | May |
|---|---|
| Agent | Read skills. Nothing else |
| Everybody in the team | Compare, propose a change |
| Two named people | Approve a new state of the list |
| Pipeline | Compare. It has no right to write |

Write the two names into the file for owners of your repository (`CODEOWNERS` on GitHub), for `.claude/**` and `skills.lock.json`. Then nobody has to remember it.

## Several machines

Each one compares with the list from the repository, and not with one that it has made itself. A machine that makes its own list after starting approves whatever is there at this moment.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

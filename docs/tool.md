# The tool

One Python file, no extra packages. In this repository it is `python tools/factory.py`. In your project it is `python .factory/factory.py`. Here we write `factory`.

| Exit code | Meaning |
|---|---|
| 0 | Passed |
| 1 | Blocked: something is wrong |
| 2 | Did not run. Never read this as "fine" |
| 3 | Incomplete: a part was not finished or not read |

## install

Copies departments into a project. It never replaces a file you have changed, unless you use `--force`.

## board

```
factory board                         show everything
factory board add "Title" --agent NAME --check "COMMAND" --files "src/**" --needs T-01 --risk high
factory board next --by NAME          claim the next ready task
factory board claim T-01 --by NAME
factory board done T-01               runs the check first
factory board stuck T-01 --why "..."
factory board reopen T-01
factory board drop T-01 --why "..."
factory board note T-01 "..."
factory board decide "..." --why "..."
factory board log
```

Everything is stored in `.factory/` as plain files that you can read.

## run

```
factory run line --agents 3 --minutes 60
factory run story
factory run fix --rounds 5
factory run review --base main --goal "..."
factory run metric --metric "COMMAND" --better lower --target 200 --protect "bench/*"
factory run upkeep
```

Agents work in copies under `.factory/worktrees`, on branches that begin with `factory/`. Nothing is merged into your branch.

Running agents uses your own plan or API credit. Start with few agents and short limits.

## gate

```
factory gate                          your checks and a secret scan
factory gate --base main              also finds deleted or skipped tests
factory gate --scope SCOPE.md --target https://test.example.com
```

## scan

```
factory scan PATH                     look for hidden dangers
factory scan .claude/skills --lock    save fingerprints
factory scan .claude/skills --verify  compare with them
```

The scanner knows common patterns. No findings does not mean safe.

## check

For this repository: are all files complete and all links right? `--fix` rebuilds `TEAM.md` and `SKILLS.md`.

## Settings: `.factory/config.json`

| Setting | Meaning | Start value |
|---|---|---|
| `agent` | `claude` or `codex` | `claude` |
| `command` | Your own agent command. It receives the task as input text | empty |
| `checks` | Commands that must pass | empty |
| `setup` | Command for each new copy, such as `npm ci` | empty |
| `agents_at_once` | For the factory line | 3 |
| `max_rounds` | Tries for each task | 5 |
| `round_minutes` | Time limit for one try or check | 20 |
| `claim_minutes` | After this time a claim can be taken over | 120 |
| `max_budget_usd` | Limit for each Claude Code call. 0 means no limit | 0 |
| `allowed_tools` | What Claude Code may use without asking | read and edit files |
| `secret_allow` | Files that the secret scan skips | empty |

These commands run on your computer. Read a `.factory` folder from someone else before you use it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

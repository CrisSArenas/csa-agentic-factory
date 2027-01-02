# The tool

Seven commands: `install`, `doctor`, `board`, `run`, `gate`, `scan` and `check`.

One Python file, no extra packages. In this repository it is `python tools/factory.py`. In your project it is `python .factory/factory.py`. Here we write `factory`.

| Exit code | Meaning |
|---|---|
| 0 | Passed |
| 1 | Blocked: something is wrong |
| 2 | Did not run. Never read this as "fine" |
| 3 | Incomplete: a part was not finished or not read |

## install

Copies departments into a project.

```
factory install --to PATH                              what fits this project
factory install --to PATH --departments data-platforms,defense
factory install --to PATH --agent codex
factory install --to PATH --guard                      also stop dangerous commands (Claude Code)
```

Without `--departments` it looks at your files and packages, and installs the base departments plus only the specialists that fit. Everything that is installed costs attention in each session, so install what you need.

**Updating** is the same command again. The tool remembers in `.factory/installed.json` what it installed. Files that you have not changed become new. Files that you have changed stay, and are listed. `--force` replaces those too.

## doctor

```
factory doctor
```

Looks at your project: Python, git, a first commit, the agent program, your checks, the skills and whether they are committed, the size of all descriptions, and the guard. For each missing thing it says what to do. Exit code 0 means ready, 3 means that something is missing.

## board

The list of tasks. A task is done only when its check has passed.

```
factory board                         show everything
factory board --watch                 keep showing it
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
factory run goal "Customers can download their invoices"
factory run goal --yes --agents 3 --minutes 90 --budget 10
factory run line --agents 3 --minutes 60
factory run story
factory run fix --rounds 5
factory run review --base main --goal "..."
factory run metric --metric "COMMAND" --better lower --target 200 --protect "bench/*"
factory run upkeep
```

| Option | For |
|---|---|
| `--agents 3` | How many work at once (line, goal) |
| `--minutes 60`, `--budget 10` | Limits for the whole run |
| `--rounds 5` | Tries (fix, review, metric) |
| `--patience 3` | Stop after so many tries without progress (metric) |
| `--protect "bench/*"` | Files that may not change (metric) |
| `--no-review` | Without the independent review. Not for risky work |

Agents work in copies under `.factory/worktrees`, on branches that begin with `factory/`. Nothing is merged into your branch. Each agent gets its role, the rules of its department, and the task with its check.

**Your own commits** during a run are taken in at the next start. **A new goal** gets its own plan, and the tasks of an earlier goal are not mixed in.

**One goal.** `run goal` lets the planner read your project and put tasks on the board. Then it stops, so that you can look. With `--yes` it builds, checks and joins them, compares the result with the goal, and plans again for what is missing, three times at most.

**How much proof a task needs:**

| Risk | What happens |
|---|---|
| low | Checks |
| normal | Checks and a review |
| high | Checks, a review, a security review and a skeptic |

Changes near logins, payments, secrets, data migrations or builds become high risk by themselves.

**Budget.** With `--budget`, no new task starts after 85%. The rest is kept for joining and the last review. Claude Code reports its cost. Codex does not, so use `--minutes` there.

**Afterwards** read `report.md` in `.factory/runs/`: result, tries, time and cost for each task. Lessons from failed tries are in `.factory/lessons.md`, and go to the next agents.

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

The scanner knows common patterns: hidden characters, loading and running code, reading keys, settings that an agent should not change. No findings does not mean safe.

## check

For this repository: are all files complete and deep enough, do all links work, does every agent name skills that exist, and does every skill have an agent that opens it? `--fix` rebuilds `TEAM.md` and `SKILLS.md`. `--only NAME` looks at one department. What it demands is in [the quality standard](quality-standard.md).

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
| `run_budget_usd` | Limit for a whole run, if you do not use `--budget` | 0 |
| `models` | Names for `strong` (plans and reviews), `standard` (builds) and `light` (docs). Empty means the usual model | empty |
| `allowed_tools` | What Claude Code may use without asking | read and edit files |
| `secret_allow` | Files that the secret scan skips | empty |

These commands run on your computer. Read a `.factory` folder from someone else before you use it.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

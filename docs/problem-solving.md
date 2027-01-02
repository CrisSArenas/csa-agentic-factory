# Solving problems

Find your sign, do the first thing, and look again.

Begin with this. It finds most of them:

```
python .factory/factory.py doctor
```

## Installing

| Sign | Reason | Do |
|---|---|---|
| `python` is not found | Windows or Mac calls it differently | Try `py` on Windows, `python3` on Mac and Linux |
| "this needs Python 3.11 or newer" | An older Python comes first | Install a newer one, and call it by its name: `py -3.12 tools/factory.py ...` |
| "run install from the csa-agentic-factory folder" | You are in another folder | `cd csa-agentic-factory` first. Your project goes behind `--to` |
| "Kept your version: ..." | You have changed this file, or it comes from a version before 3.0 | Nothing, if it is yours. Otherwise run it once with `--force` |
| Fewer skills than expected | It installed what fits your project | Add a department: `--departments NAME`, or `all` |
| `/plugin` is not known | An old Claude Code | Update it, or use the way with the tool |

## Skills and agents

| Sign | Reason | Do |
|---|---|---|
| A skill does not open | The request uses other words than its description | Say its name: "Use the review-code skill" |
| The wrong skill opens | Two are near each other | Name the right one, and look at "Not for" in both |
| The agent does not see the skills | It runs in a copy, and they were never committed | `git add .claude/skills .factory`, then commit |
| Everything became slow or vague | Too many skills take up attention | Install fewer departments. `doctor` tells you the size |
| It knows a skill, but not the script | Plugins lie in another folder | Ask: "Run the script from the folder of this skill" |
| With Codex, subagents are missing | Codex reads skills from `.agents/skills`, roles from `.factory/agents` | Install with `--agent codex` |

## The board and the loops

| Sign | Reason | Do |
|---|---|---|
| "this needs a git repository with at least one commit" | Copies need a starting point | `git add -A`, then `git commit -m "Start"` |
| "no task is ready" | All tasks wait for one | `factory board`: which task is at the beginning of the chain? |
| A task is STUCK | It used its rounds | Read the last problem. Cut the task, or make its check clearer. Then `factory board reopen T-01` |
| The task fails only in its copy | Packages are not installed there | Set `"setup": "npm ci"` in `.factory/config.json` |
| "These files are outside the task" | It did more than asked | Is it needed? Widen `--files`. If not, let it run again |
| The check is red, and the code is right | The check is wrong | Repair the check yourself. An agent may not change what measures it |
| A run was stopped in the middle | Nothing is lost | Start it again. It continues |
| The result is not in my branch | That is on purpose | `git diff HEAD...factory/integration`, then `git merge factory/integration` |
| It costs more than expected | No limit, or too many agents | `--budget`, `--minutes`, fewer agents. The report shows where it went |

## Checks and security

| Sign | Reason | Do |
|---|---|---|
| "possible secret" for an example | It has the form of a real key | Use an obvious placeholder, such as `YOUR-KEY`. If it must stay: `secret_allow` |
| It **is** a real key | It was visible, so it is known | Exchange it first, then clean up: `secret-sweep` |
| "Tests were weakened" | A test was deleted or skipped | If you wanted that, do it yourself in a separate commit |
| The guard stops a harmless command | It reads only the text of the command | Run it yourself, if you are sure |
| `gate --scope` says no | A field in `SCOPE.md` is missing, or the date is over | The owner completes it. Never an agent |

## The answer is not good

| Sign | Do |
|---|---|
| "Done", without proof | "Show me the command and its output" |
| Long and general | "Which file, which line? At most ten lines" |
| It builds more than you asked for | Say what is **not** included, in the same sentence as the wish |
| It agrees with everything | Ask without your opinion: "What is wrong with this?" |
| Three tries, same mistake | Stop. Ask: "What do you believe about this, and how could we check it?" Then begin again in a new session with the answer |
| You do not understand it | "Explain it to someone who has never seen this project" |

## Still stuck?

Open an [issue](https://github.com/CrisSArenas/csa-agentic-factory/issues) with the command, the complete message, your system and the output of `doctor`. Look at it before you send it, and remove names, paths and keys. Security problems go [this way](../SECURITY.md).

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

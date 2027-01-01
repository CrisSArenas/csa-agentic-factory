# It is red

```
BLOCKED  changed: review-code
BLOCKED  new: helper-tools
2 skills compared, 2 differences
```

## Look, in this order

1. `git status`, `git diff -- .claude/skills`: in the repository? Who, when?
2. No difference in git, and still red: line endings, or the list is older than the last wanted change
3. Not in git: look at the time of the file, and what ran at this time
4. Read the difference. What does it make the agent do?

| It is | Then |
|---|---|
| Wanted, somebody forgot to save | Read, save, commit both |
| Line endings | `.gitattributes`, once anew, compare the contents |
| Extra file by the system (`.DS_Store`, `__pycache__`) | Delete it, put it on the ignore list of git. Scripts: `PYTHONDONTWRITEBYTECODE=1` |
| The agent "improved" it | Put back. Take away the right to write. Good idea? Then by a proposal |
| Update by a tool | Switch off automatic updates for these |
| Nobody knows | Treat as an attack: below |

## Nobody knows

1. Stop agents that use these skills
2. Keep a copy of the changed state, with times
3. What has it done since the change? Runs, commands, network. `agent-tracing`
4. What was within its reach: exchange keys
5. How did somebody get to the folder: account, other skill, package script, synchronizing?
6. Go back to the approved state
7. `security-incident`, if something could have gone out

## Red each day

People get used to it, and save blindly. Where does it come from? Skills that are still being worked on do not belong into the locked folder. Own folder for drafts.

## Green, and it behaves differently

Then it was not the skill. Look at: other skill with a similar description, rule file, model, tools, version of the program. Compare runs.

## List has a conflict in git

Both have changed something. Do not put lines together by hand. Bring both changes in, read, then save anew once.

## Exit code 2

File is missing, cannot be read, folder wrong. Not "probably fine". In a script without `set -e`, exactly this goes through quietly.

## Somebody wants it quicker

"Just save it, we release in ten minutes." Then take the **old** state for this release. It was approved, it worked yesterday. The new one is read tomorrow. A lock that is opened when it is inconvenient is none, and everybody learns that within a week.

## Nobody has time to read the difference

Then the difference is too large. Smaller updates, more often, or fewer skills. 40 changed lines are read by everybody. 4,000 by nobody, whatever stands in the commit.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

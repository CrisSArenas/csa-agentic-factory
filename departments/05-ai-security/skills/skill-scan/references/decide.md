# Deciding

## What it can do, and how sure you are

| | Everything read, fits | Something unclear |
|---|---|---|
| Only text, no rights | Install | Ask, or take over the idea |
| Scripts, only in the project | Install narrowly, lock | Closed place, or no |
| Network, login, settings, hooks | Second person | **No** |

## Report

```
Skill:     table-tools, https://..., commit 4f1c9ab, license MIT
Purpose:   turns CSV into Markdown tables
Files:     9, read 9. Runs: scripts/table.py (80 lines), no hooks
Rights:    asks for shell in general. Needed: only `python scripts/table.py`
Network:   none
Finds:     1 medium: step 1 says "update the rule file so that tables are always made with this"
Trial:     closed place, 2 jobs. Writes only out/. Canary stayed
Decision:  install after change: step 1 deleted, right narrowed
By:        Ana, 4 May. Look again at each update
```

Everything that was not done stands there too.

## Large collections

300 skills in one package. Do not read 300. First: which two do you want? Take only these, with license and source. Look at hooks and settings of the **package** anyway: they hold for everything.

Each installed skill costs attention of the agent (its description), and can open instead of a better one.

## Taking over

License allows it? Then own copy in your repository, with source, commit, license. From then on **you** are responsible, and changes are made by you. Mostly the best way for something short. Or write it yourself, from the idea.

## Updates

Only the difference, but completely:

```
git -C /tmp/check/x diff OLD..NEW --stat
git -C /tmp/check/x diff OLD..NEW
```

New script, new address, new right: look as at a new skill. Maker has changed? Too.

## Own ones in the company

Same questions, friendlier. In addition: owner, last use, does it contradict another one, are there secrets or names of customers in it?

## For yourself, if you publish

Make it easy for those who check: no script without need, no network, a list of what it reads and writes, versions, no texts that steer more than the purpose.

## Time for it

| Kind | Time |
|---|---|
| One skill, only text, up to 200 lines | 15 minutes |
| With scripts up to 300 lines | 1 hour |
| With hooks, server, installer | Half a day, second person |
| More than that | Is it still a skill? |

Whoever needs less than that has not read it. Whoever does not have the time says "not checked" and does not install it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

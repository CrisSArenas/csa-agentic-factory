# Where rights hide

Checked on 2027-01-01 for Claude Code: [permissions](https://code.claude.com/docs/en/permissions), [hooks](https://code.claude.com/docs/en/hooks). Other programs have the same kinds under other names.

## Agent on a computer

| Place | What |
|---|---|
| `.claude/settings.json`, `.claude/settings.local.json` | Rules of the project, and the "don't ask again" of this person |
| `~/.claude/settings.json` | For all projects |
| Settings of the company | Win over all others |
| `.mcp.json` and servers of the user | Each server brings tools, and runs with your rights |
| Hooks | Run by themselves, without asking |
| Skills, plugins, agents | Can bring tools, hooks and scripts |
| Mode | One that asks for nothing? |
| Environment | `env` shows the **names**: tokens in there can be read by each command |
| Home folder | `.ssh`, `.aws`, `.kube`, `.npmrc`, login of `gh`, browser |

Count: `grep -c '"' .claude/settings.local.json` shows quickly how much has gathered.

## Order of rules

In Claude Code: first deny, then ask, then allow. The first hit counts, also if another rule is more exact. An `allow` cannot make an exception in a `deny`. Look it up for other programs: it is different there, and errors here are silent.

## Pipelines

- Rights of the built-in token, in each workflow
- Secrets that a workflow can read, also one started by a stranger's pull request
- Account with which it deploys
- Who may **change** workflows? They have all these rights too

## Services

- Tokens of persons that were used "only for now"
- Apps with access to the repository, chat, drive
- Service accounts: last use, keys
- Webhooks: who may call, what does it start?

## Agents in products

- Account with which tools ask the database
- Scopes of the tokens at other services
- Whose rights count: those of the user, or of the program?

## Table

| Who | Right | Really means | Used in 60 days | Reason | Owner | Ends |
|---|---|---|---|---|---|---|
| nightly agent | token `...4f2c` | write in **all** 41 repositories | 1 repository, reading | "was easier" | nobody | never |

Column 3 is the work. Write it as a sentence that starts with "could": "could delete each repository".

## What was used?

Logs of the agent, log of the cloud, "last used" at tokens, log of the database by user. Nothing there? Turn it on now, look again in a month.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# From wide to narrow

| Wide | Why too wide | Narrow |
|---|---|---|
| Every command | | The five that were used: `npm test`, `npm run lint`, `git status`, `git diff *`, `git log *` |
| `git *` | `git config`, `git push --force`, and aliases run anything | Subcommands one by one |
| `npm run *` | Runs what stands in `package.json` | Name of the script, and `package.json` with a question |
| `python *`, `node *`, `bash *` | Is the same as every command | Exact file, or a box |
| `curl *` | Sends data anywhere | Away. Reading tool with list of addresses |
| Reading everything | Keys in the home folder | Project, and `deny` for `.env`, `secrets/**`, `~/.ssh/**` |
| Writing in the project | Settings, pipelines, hooks lie there too | With a question: `.claude/**`, `.github/**`, `*.lock`, `skills.lock.json` |
| Token of a person | Everything that they may | Token for one repository, reading, 30 days |
| Database as owner | | Own user, only views, rows by user |
| All tools of a server | | Only those needed |

## Example

```json
{
  "permissions": {
    "allow": ["Bash(npm test)", "Bash(npm run lint)", "Bash(git diff *)", "Bash(git log *)"],
    "ask":   ["Edit(./.github/**)", "Edit(./.claude/**)", "Edit(./package.json)", "Bash(git push *)"],
    "deny":  ["Read(./.env)", "Read(./secrets/**)", "Read(~/.ssh/**)", "Read(~/.aws/**)"]
  }
}
```

What this does **not** do: a `deny` for reading holds for the reading tools. A program that is started by an allowed command (a test!) can still open the file. Who wants to be sure, takes the file out of reach: `sandbox-setup`.

## Rules, box, both

| | Protects against | Not against |
|---|---|---|
| Rules | Mistakes, the usual ways | A clever way around through an allowed program |
| Box | Also that | What lies inside, open network |

Without a person watching: always a box. Rules in addition.

## Questions that are still asked

Too many, and people press yes blindly. Allow what is harmless and frequent, exactly. Ask for the rare and bad. Count: more than about ten questions an hour is too much.

## By time

Right for an hour, for this task, and then gone: temporary tokens (OIDC in pipelines, short roles in the cloud). Better than each list.

## Apart

The agent that reads foreign issues has no token for writing. Another one, which only gets "number, label", sets the label.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

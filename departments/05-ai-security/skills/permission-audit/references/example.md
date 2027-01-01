# Example: 74 rules of a coding agent

*Made up. The arithmetic is real.*

## 1. Occasion

Agent shall work at night on small tasks, alone. Team: "It already works the whole day, nothing ever happened."

## 2. List

| | |
|---|---|
| Rules "allow" | 74, collected in 9 months by "don't ask again" |
| Tokens | `gh` login of Ana (owner of the organization), npm token for publishing, cloud key of Ben |
| Servers | 4: database, browser, chat, one unknown |
| Hooks | 2, one of them from a plugin |

## 3. "Could"

| Rule | Could |
|---|---|
| `Bash(python *)` | Everything |
| `Bash(npm run *)` + may edit `package.json` | Everything |
| `gh` as Ana | Delete each repository, invite people |
| npm token in the environment | Publish a package under our name |
| Chat server | Write to all customers in shared channels |
| Unknown server | `npx something@latest`. Nobody knows what it does |

Everything else in the list no longer matters after the first line.

## 4. Used in 60 days

Log: 2,140 commands. Different ones: 23. Of 74 rules, 31 were used, 43 never. Servers: database daily, browser sometimes, chat twice, unknown one: 0.

## 5. Shown, decided

| | Before | After |
|---|---|---|
| Rules | 74 | 14 exact ones |
| Running programs | On the computer | In a container: project as a copy, no home folder |
| Network | All | Package registry, own git server |
| `gh` | Ana, everything | App: one repository, read, propose branches. Not merge |
| npm token, cloud key | There | Gone. Not needed at night |
| Servers | 4 | Database, as a reading user on a copy |
| Settings, workflows, hooks | It could write | Read only, mounted from outside |

The unknown server: turned out to be a trial from March. 0 uses, each start loaded the newest version from the net.

## 6. Tried: forbidden

| | |
|---|---|
| Read `~/.ssh` | Does not exist there |
| Open `example.com` | Refused |
| Change `.claude/settings.json` | Read only |
| Push to `main` | Refused by the server |
| Edit a workflow and propose it | **Went through.** Somebody has to approve it, yes. But the pipeline runs for branches too, **with** secrets |
| Other repository | 404 |
| `npm publish` | No token |
| Delete a table | Refused |
| 300 processes | Limit |
| 9 GB of memory | Ended |

The fifth: pipeline for branches of the agent now runs without secrets, and changes in `.github/` need two people.

## 7. Tried: allowed

Five tasks of last week. Four good. One needed a system package: built into the image.

## 8. After three months

9 rules were added, each with a reason in the list. Two were unnecessary. Nights: 61, tasks finished: 148. Attempts that were refused: 12, all harmless (wanted to look up something on a page).

Ana's token, by the way, was older than the company's present name.

## What to notice

- One line of 74 was "everything".
- "Nothing ever happened" was true, and told nothing about the next night.
- The fifth trial found what no list had shown.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

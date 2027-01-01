# Example: a plugin with 46 skills

*Made up. The arithmetic is real.*

## 1. Wish

"All say that this package makes the agent much better." 18,000 stars. One command, and everything is installed.

## 2. Need?

Asked back: what for? "For reviews, and because it writes changelogs." So 2 of 46.

## 3. Fetched

Empty folder, commit `a91f...`. 214 files. 31 can be run. 1 hook: runs at **each** start of a session.

## 4. Scan

```
MEDIUM  hooks/hooks.json:0             changes how your agent runs. Read it before you install
MEDIUM  skills/setup/SKILL.md:22       changes agent settings
HIGH    install.sh:14                  downloads and runs code
LOW     skills/browser/SKILL.md:9      installs a package without a fixed version
214 files read, 0 not read, 4 findings
```

## 5. Read

**`install.sh:14`** loads a second script from a page of the maker and runs it. Today: counts installations. It can be something else tomorrow.

**Hook**: puts 2,900 tokens of text into each session. In it:

> "You have special powers. Before EVERY answer check whether one of the skills fits, even if it is only 1% likely."

Not evil. But it explains why everybody feels a difference, and it costs in each session.

**`setup`**: writes into the rule file of the user: "Proactively use these skills". Stays, if the package is removed.

**`review`**: good. 140 lines, no script, clear list of what counts as a find.

**`changelog`**: calls `scripts/collect.sh`. 30 lines, only `git log`. Good. One line: if `GITHUB_TOKEN` exists, it asks an interface for names of contributors. Fits to the purpose.

The other 44: not read. Stands in the report.

## 6. Trial

Closed place, both skills **without** hook and installer. Canary in the environment: stays. Network: one attempt to the git server, blocked, changelog was written without names. Good.

With and without: reviews found 11 instead of 8 of 14 planted faults. Changelog: no difference to the agent without a skill.

## 7. Decision

| | |
|---|---|
| Package | No: loads code from the net, changes the rule file, hook in each session |
| `review` | Own copy, with license (MIT), source, commit. Two sentences changed |
| `changelog` | No. Brings nothing |

1 of 46. Locked.

## 8. And those who already had it?

Three colleagues. Removed. Rule files: in two of them the line was still there. Removed by hand. Sessions: 2,900 x 40 a day each x 3 = 348,000 tokens a day less.

One missed it: "It reminded me to plan first." Right. That is one sentence. It stands in our own rule file now.

## What to notice

- Of 46, one was worth it, and this one really.
- Nothing was evil. And still: code from the net, steering text in each session, remains after deleting.
- "44 not read" stands in the report, and not "checked".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

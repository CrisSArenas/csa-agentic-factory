# When it breaks, or has happened

## After narrowing, something fails

| Message | Missing |
|---|---|
| "Resource not accessible by integration" | A right for this job. Which call? Look it up, give this one |
| Push is refused | `contents: write`, or protected branch. Should it push at all? |
| Comment does not appear at forks | Right. Two workflows, see patterns |
| OIDC: "not authorized" | `sub` is different. Print it (no secret): branch, tag, environment give different ones |
| Action fixed, security update is missed | Tool for updates proposes new commits, with waiting time |

Narrow one workflow after the other, and not all on Friday.

## Something has happened

Signs: unknown workflow run, new version nobody made, secret in the log, runs at odd hours, new runner.

1. Switch off the workflow, hold publishing
2. **All** secrets that this workflow could see: exchange. Not only the one in the log
3. Which runs since when? Keep logs, they are deleted after some time
4. What was published since then? Withdraw, warn
5. Caches and own runners: away, new
6. Who changed what in workflows, rights, runners?
7. `security-incident`

Secrets are hidden in logs, and simple tricks make them visible (encoded, turned round). So "it was `***`" is no proof.

## "But we are private"

Then strangers are: each person with reading rights, each stolen account, each package, each foreign action. Fewer, but the same ways.

## Own runners

Needed because of speed or network? Then: new machine for each job, only private repositories, own network, no access to other things, cloud data address blocked. A machine that lives for weeks remembers what the last job left.

## Nobody reads workflows in reviews

File for owners: `.github/` belongs to two people. And a check (zizmor, actionlint) in the pipeline. New finds red, old ones as a list with a date.

## Too many finds

Sort: strangers can start it **and** secrets: today. Secrets without protection of the environment: this week. Unfixed actions: with a tool, in one go. Style: never mind.

## "That would take weeks"

Three things on one day bring most of it: delete dead workflows, `permissions: {}` at the top, and no secrets in anything that strangers can start. The rest follows in portions.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

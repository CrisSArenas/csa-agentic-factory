# Example: 23 workflows of a project

*Made up. The arithmetic is real.*

## 1. Occasion

Program is to become open source on Friday. "Look over the code again." Code was fine. Nobody had thought of `.github/`.

## 2. List

23 workflows. 9 had not run for a year. Deleted: 9. Of 14:

| | |
|---|---|
| Strangers can start | 5 |
| of these with secrets or writing | **3** |
| Foreign actions | 31, fixed to a commit: 2 |
| Secrets at the repository | 17. Used: 11 |
| Without `permissions` | 12 |

## 3. The three

**A, `preview.yml`.** `pull_request_target`, fetches the proposal, `npm ci && npm run build`, puts a preview on the net. Secret: cloud key. So: each stranger writes a `postinstall`, opens a proposal, has the key. In the private repository it was fine. On Friday it would have been open to everybody.

**B, `triage.yml`.** Started by new issues. An agent reads the issue, sets labels, comments. Token: `contents: write`, "was easier". Title is put in with `${{ }}`.

Tried in a test repository, title: `"; echo BLUEBIRD; "`. Log: `BLUEBIRD`. Direct way, without any AI.

**C, `bench.yml`.** Comment "/bench" starts a measurement on an **own machine** in the office network.

## 4. Repaired before Friday

| | |
|---|---|
| A | Two workflows. Building without secrets. Second one puts up finished files, only after a person has set an approval, in an environment with a key only for the preview |
| B | Title as a variable. Agent: reading only, gives back `{"labels": [...], "area": "..."}`. Second job: only labels from a list |
| C | Only people with writing rights, checked by code. Machine new each time, in an own network |
| Rights | `permissions: {}` everywhere, then singly. 2 workflows failed on the first day, 1 right each |
| Actions | All 31 on commits, tool proposes updates after 7 days |
| Secrets | 6 unused deleted **and** made invalid. 8 into environments. Cloud by OIDC: 3 long keys away |

17 - 6 - 3 = 8. Yes.

## 5. OIDC, tried

First version: `repo:firm/prog:*`. Trial from an own branch without approval: got the key for production. Changed to `environment:production`. Trial: refused.

## 6. After opening

Within 8 days, three proposals with strange changes: one had only `postinstall` changed. Built in the closed job, found nothing, was closed.

Two weeks later, an action that is used by many was taken over, the tag moved. Ours are on commits: not hit. The notice came on a Sunday, and nobody had to get up.

## 7. Check

zizmor in the pipeline. In the first half year 6 new finds in proposals, all from copied examples.

## What to notice

- Private -> public changes who is "a stranger". The same file becomes a hole.
- The hole at the agent was an ordinary one: text in a command.
- Nine dead workflows were the easiest part of the repair.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

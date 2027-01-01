---
name: pipeline-audit
description: "Checks build and release pipelines for ways in: what strangers can start, outside text in commands, rights and secrets per job, unfixed actions, caches and artifacts that cross borders, self-hosted runners, release login and AI agents inside workflows. Use for GitHub Actions, GitLab CI or similar, before making a repository public, after adding a workflow or an agent to CI, or when a deploy key is stored in the pipeline."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Pipeline audit

The pipeline can do everything: read the code, change it, publish packages, reach production. And it starts by itself, often because of something that a **stranger** has done: opened a pull request, written a comment. Who controls the pipeline needs no hole in the product. Nevertheless workflows are copied from examples, and nobody looks at them in a review. Three questions find most of it: who can start it, what does it run, what does it hold in its hands?

## When to use

- Repository has automatic builds, and becomes public or gets strangers' proposals
- New workflow, new action, new runner
- An AI agent works in the pipeline
- Keys for production lie in it

Building a good one: `ci-setup`. Packages: `dependency-risk`. Rights of agents: `permission-audit`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading files and settings | Changing rights, secrets, protections |
| Trial in an own test repository | Trials in the real one. Never with the real secrets |

Do not write down values of secrets. Report holes confidentially.

## Steps

### 1. List

All workflows, also old ones and those in other branches. For each: started by what, by whom, rights, secrets, where it runs, what it publishes.

### 2. Who can start it?

Pull request from a fork, comment, issue, schedule, other workflow, by hand. Mark all that strangers can.

### 3. Strangers' code with secrets?

The worst combination. In GitHub: `pull_request_target` or `workflow_run`, and then fetching the code of the proposal and running something. [Patterns](references/patterns.md).

### 4. Strangers' text in commands?

Title, name of the branch, comment, straight into `run:`. Becomes a command.

### 5. Rights

`permissions: {}` at the top, each job gets what it needs. Secrets only in the job, better only in the step.

### 6. Foreign actions

Fixed to the complete commit, and not to a tag: tags can be moved. What do they load themselves?

### 7. What crosses borders?

Caches, artifacts, outputs, from an untrusted job into a trusted one. Treat them as strangers' text.

### 8. Release

Own environment with approval, only from the protected branch. Login by short-lived identity (OIDC) instead of stored keys, bound to repository **and** branch or environment.

### 9. Runner

Own machines never for public repositories. After each job new.

### 10. AI in the pipeline

It reads strangers' texts. So: no secrets, reading only, result as data that another job checks. [Agents](references/patterns.md).

### 11. Protect the files

Changes to workflows need a second person. Who may change them has all their rights.

## Done when

- Table with all workflows is complete
- Nothing of strangers runs with secrets or writing rights, tried in a test repository
- Actions are fixed, rights smallest, long-lived keys are gone or have a date
- A check runs in the pipeline itself

## Common mistakes

- "Only for a label": label set, and afterwards the code is changed.
- One token for everything.
- Action fixed, but it loads `latest` itself.
- OIDC with `repo:firm/*`.
- Forgotten workflow from 2021.

## Files

| Open | When |
|---|---|
| [references/patterns.md](references/patterns.md) | Dangerous and safe, side by side |
| [references/release.md](references/release.md) | Login, environments, proof of origin |
| [references/failures.md](references/failures.md) | Something breaks, or something has happened |
| [references/example.md](references/example.md) | 23 workflows of a project |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

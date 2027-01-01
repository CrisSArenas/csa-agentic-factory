---
name: pipeline-audit
description: "Checks build and deploy automation for ways to steal secrets or change what is released. Use when adding or changing CI files, and before open-sourcing a repository."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Pipeline audit

## When to use

- The repository has automatic builds, tests or deployments.
- An AI agent works inside the build.

## Steps

1. List all the workflows: what starts them, which rights, which secrets, where they run.
2. Find those that strangers can start: pull requests from forks, comments, issues.
3. Make sure that no stranger's code or text runs together with secrets or write access.
4. Look for outside text placed directly into commands: titles, branch names, comments.
5. Set rights to read-only by default, and add more only per job.
6. Fix the versions of outside actions to a full commit id.
7. Protect the release: approval, a separate environment and short-lived login instead of stored keys.
8. Check caches and files that go from an untrusted job to a trusted one.
9. If an AI agent reads issues or pull requests, treat that text as hostile and give it few rights.

## Safer way to use outside text

```yaml
permissions:
  contents: read
steps:
  - env:
      TITLE: ${{ github.event.pull_request.title }}
    run: echo "$TITLE"
```
The value goes through a variable. It never becomes part of the command.

## Done when

- Each workflow has its own smallest rights.
- Nobody outside the team can reach a secret or start a release.

## Common mistakes

- One token for everything.
- Trusting an action because many people use it.
- Runners on your own computers for public repositories.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

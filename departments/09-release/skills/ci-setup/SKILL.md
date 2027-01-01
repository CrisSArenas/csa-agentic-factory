---
name: ci-setup
description: "Adds automatic checks that run on every change, quickly and with few rights. Use when a project has no CI, or when CI is slow, random or unsafe."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# CI setup

CI means: a server runs your checks for every change.

## When to use

- A new repository, or checks that people run by hand.

## Steps

1. Write the commands: install, format, types, tests, build. Run them on a clean copy.
2. Create one workflow that runs them on each pull request.
3. Set the rights to read-only.
4. Fix the versions of tools and actions.
5. Turn on the cache for downloads.
6. Cancel old runs when a new change arrives.
7. Set a time limit for each job.
8. Make the check required before merging.
9. Break something on purpose, and see it go red.

## Small start for GitHub

```yaml
name: checks
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
concurrency:
  group: checks-${{ github.ref }}
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4   # for more safety, use the full commit id
      - uses: actions/setup-node@v4
        with: { node-version: 22, cache: npm }
      - run: npm ci
      - run: npm test
```

## Done when

- A bad change is stopped, and you have seen it.
- The normal run takes less than ten minutes.

## Common mistakes

- Trying again until it is green.
- Secrets in jobs that run code from strangers. See the `pipeline-audit` skill.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

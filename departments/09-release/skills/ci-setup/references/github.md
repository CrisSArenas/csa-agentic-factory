# Template for GitHub Actions

*Checked on 2027-01-01: [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), [secure use](https://docs.github.com/en/actions/reference/security/secure-use). Commit ids read from the official repositories on the same day. Node 26 has been the long-term version since October 2026.*

## The file

`.github/workflows/checks.yml`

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
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
jobs:
  quick:
    runs-on: ubuntu-24.04
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-node@8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce  # v7.2.0
        with:
          node-version: 26
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm run types
  test:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-node@8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce  # v7.2.0
        with:
          node-version: 26
          cache: npm
      - run: npm ci
      - run: npm test
      - run: npm run build
```

## Why each line

| Line | Reason |
|---|---|
| `pull_request` | Runs without secrets for changes from forks |
| `push: main` | Two good changes can break each other |
| `permissions` | The key of the run can only read |
| `concurrency` | Old runs of the same pull request stop. On main each commit keeps its result |
| `ubuntu-24.04` | `latest` changes one day, and then nobody knows why it is red |
| `timeout-minutes` | The standard is 360 minutes. A hanging test costs six hours |
| Commit id | A tag can be moved to other code, a commit cannot |
| `persist-credentials: false` | The key does not stay in the folder for later steps |
| `npm ci` | Installs exactly the lock file |

Python instead: `actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0  # v7.1.0`, with `python-version` and `cache: pip`.

## Keep the versions fresh

Fixed does not mean old. `.github/dependabot.yml`:

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule: { interval: weekly }
```

## Make it required

Settings, Rules, Rulesets, new rule for the main branch: pull request required, status checks `quick` and `test` required, force push forbidden, no exceptions for admins. Since this changes rights, the owner does it.

Attention: a required check which does not run because of `paths` stays open forever, and blocks. Leave the workflow running, and skip the expensive steps inside.

## Publishing is another job

Anything with secrets goes into its own workflow, which starts only from the main branch or from a tag, with an `environment` that somebody has to approve. For cloud providers use short-lived identities (OIDC) in place of saved keys. More in `pipeline-audit` and `ship`.

## Dangerous

| You see | Why |
|---|---|
| `pull_request_target` with a checkout of the change | Code from strangers with secrets |
| `${{ github.event.pull_request.title }}` inside `run:` | A title becomes a command. Pass it through `env:` |
| `permissions: write-all` | Each action in the run may change everything |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

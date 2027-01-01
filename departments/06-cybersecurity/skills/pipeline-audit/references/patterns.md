# Dangerous and safe

Checked on 2027-01-01: [secure use of GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use). Tool that finds much of it: [zizmor](https://github.com/zizmorcore/zizmor).

## Text in commands

```yaml
# dangerous: the title becomes part of the script
- run: echo "Title: ${{ github.event.pull_request.title }}"

# good: as a variable, in quotes
- env:
    TITLE: ${{ github.event.pull_request.title }}
  run: printf 'Title: %s\n' "$TITLE"
```

Strangers' text: title, text, comments, **names of branches**, names of authors, commit messages, labels, names of files. Also in `actions/github-script`: via `process.env`, and not inserted.

## Code of strangers with rights

| Event | Secrets, writing | Runs code of |
|---|---|---|
| `pull_request` from a fork | No | The proposal. Good for tests |
| `pull_request_target` | **Yes** | The main branch. Dangerous as soon as the proposal is fetched **and** something of it runs |
| `workflow_run` | **Yes** | The main branch. Artifacts come from the untrusted one |
| `issue_comment`, `issues` | **Yes** | The main branch. Text from strangers |

"Something of it runs" means also: `npm install`, `make`, tests, settings of a linter, `.npmrc`.

**Safe**: two workflows. First (`pull_request`) tests, without secrets, writes a result as a file. Second (`workflow_run`) reads the file as **data** (number, yes or no, checked by form), and comments. Fetches no code.

## Rights

```yaml
permissions: {}
jobs:
  test:
    permissions: { contents: read }
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@FULL_COMMIT_ID  # v7.0.1
        with: { persist-credentials: false }
```

Without `persist-credentials: false`, the token remains in the folder, and everything after it can read it, also an uploaded artifact.

## Cache and artifacts

A job of strangers writes into the cache, and the release job reads it: poisoned. Release without a cache, or with an own key. Artifacts: unpack into an empty folder, check form and size, never run.

## Agents in the pipeline

| | |
|---|---|
| Reads issue, sums it up | No tools, no secrets except for its own. Result: fixed fields |
| Sets labels | Second job, list of allowed labels |
| Writes code | Closed place, pushes to `agent/*`, normal pipeline without secrets, person |
| Started by comments | Only by people with writing rights, checked by code |

Its own key for the model is a secret too: does strangers' text get there, and can it print?

## Others

GitLab: protected variables only for protected branches, pipelines of forks without secrets, `include` fixed to a commit. Jenkins: proposals of strangers do not use **their** `Jenkinsfile`.

## Find them quickly

```
grep -rnE "pull_request_target|workflow_run|issue_comment" .github/workflows
grep -rnE "run:.*\\$\{\{ *github\.(event|head_ref)" .github/workflows
grep -rnE "uses: [^@]+@(v|main|master)" .github/workflows
grep -rLE "^permissions:" .github/workflows
grep -rn "self-hosted" .github/workflows
```

Second line misses scripts over several lines. So read all `run: |` blocks by eye.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

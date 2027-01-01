---
name: ship
description: "Brings finished work to the users: clean state, fresh checks on the exact commit, a pull request that can be reviewed, approval by the owner, a release that is marked and repeatable, a look at the real system, and a known way back. Use when a change is done and should be merged, published, tagged or deployed, or when someone asks 'is it out?' or 'can we release?'."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Ship

"Finished" means three different things: the code is written, the code is merged, the user has it. Only the third one counts. Between them lie the places where good work gets lost: an old test result, a forgotten setting, a green build that runs nowhere. This skill closes them, one after another, and **asks the owner before everything that others can see**.

## When to use

- A change is done, and it has to go out
- A pull request has to be prepared
- A version has to be published, a service has to be deployed

Large or dangerous: afterwards `rollout`. Judging the change: `review-code`. Something broke during the release: `incident`. Changing the database: `schema-change`.

## Safety first

Merging, publishing, deploying and announcing need a yes of the owner, **for this time**. An old yes does not count for a new release. A published version can often not be taken back: packages are copied within minutes. Secrets come from the store, and never into a command line, text or picture.

## Steps

### 1. Clean state

```
git status
git fetch origin && git log --oneline origin/main..HEAD
git diff --stat origin/main...HEAD
```

Right branch? Nothing left over? Only what belongs to it? Up to date with main?

### 2. Read everything once more

As a stranger. Look for: debug output, commented-out code, keys, names of customers, large files, changes by chance.

### 3. Run all checks now

On exactly this commit. Results from this morning do not count, if something has been added since.

### 4. Prepare the pull request

What, why, proof, risk, way back. Small enough to be read. Template: [pull request](references/pull-request.md).

### 5. Reviews

The one who built it does not approve it. For login, rights, money, packages and pipelines also `security-diff`. Answer each comment. After new commits: check again.

### 6. The way back

Before you go forward: how do we get back, how long does it take, who does it? Does the old version understand the new data? If there is no way back, say so to the owner, in this sentence.

### 7. Ask for the yes

One question with everything in it: what, which commit, for whom, when, risk, way back. Then wait.

### 8. Release

Build once, and take **the same** result through all stages. Mark it with the version and the commit. Kinds of releases: [releasing](references/release.md).

### 9. Look at the real system

Is the right version running? Does the main task work, tried by you? Errors and speed compared with the hour before. Watch for at least as long as the slowest usual sign needs.

### 10. Close it

Changelog, docs (`docs-sync`), ticket, old branches, tell those who were waiting. Note what was difficult, see `learn`.

## Done when

- The owner has said yes to exactly this commit
- The real system runs this version, and you have seen it
- The way back is written down, and somebody is there who can go it
- Changelog and docs fit

## Common mistakes

- "Just a small change, no need to test it."
- Building again for production. Then something runs there that nobody has tested.
- Green build = released. Nobody opened the page.
- Three topics in one pull request.
- Releasing on Friday evening and going home.
- Skipping the setting in production, because it was there in the test system.

## Files

| Open | When |
|---|---|
| [references/pull-request.md](references/pull-request.md) | Commits, text, size, comments |
| [references/release.md](references/release.md) | Versions, changelog, kinds of releases, looking afterwards |
| [references/failures.md](references/failures.md) | Conflicts, no approval, half released, wrong version |
| [references/example.md](references/example.md) | A setting that was missing |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

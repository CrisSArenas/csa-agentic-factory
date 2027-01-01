---
name: ci-setup
description: "Builds automatic checks that run on every change: same commands as at home, clean copy, few rights, fixed versions, cache, time limits, a required check before merging, and proof that a bad change is really stopped. Use when a project has no CI, when CI is slow, random, expensive or has too many rights, or when 'it works on my computer' comes up."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# CI setup

CI means: a clean computer runs your checks for each change, before it reaches the others. Its value is **trust**. If green means "good" and red means "broken", people work quickly. If red sometimes means "start it again", it is worth nothing, no matter how many checks it has. So: few, quick and reliable checks first.

## When to use

- New repository, or checks that people run by hand
- Runs take more than ten minutes, or are red by chance
- Nobody knows which rights the pipeline has

Which checks and limits: `quality-bar`. Attacks on the pipeline: `pipeline-audit`. Building and storing artifacts for data projects: `build-pipeline`. Releasing: `ship`.

## Safety first

A pipeline is a computer that has keys and runs the code of others. Therefore: rights read-only, secrets only in the job that needs them, never in runs for code from strangers. Changing branch rules, buying minutes and adding secrets are decisions of the owner. You name the secret and its place, and the owner enters the value.

## Steps

### 1. First on your own computer

Write down the commands for install, form, types, tests, build. Run them on a **clean copy**:

```
git clone . ../clean-copy && cd ../clean-copy
```

What fails here would also fail in CI: forgotten files, tools that only you have.

### 2. One command

Put everything behind one name, such as `npm run check` or `make check`. CI calls exactly this one. Then people, agents and CI never have different opinions.

### 3. One workflow

On each pull request, and on the main branch. Ready template with explanations: [GitHub](references/github.md). Other systems: same ideas, other words.

### 4. Rights and versions

`permissions: contents: read` at the top. Foreign actions with the complete commit id, and the version as a comment. Versions of languages and tools fixed in files of the project.

### 5. Time

Save downloads, run jobs side by side, cancel old runs, a time limit for each job. Goal: under ten minutes, first answer in two. See [speed](references/speed.md).

### 6. Make it required

A rule for the main branch: only by pull request, this check has to be green, also for admins. Without it, CI is a suggestion.

### 7. Prove it

Open a pull request with a broken test, one with a type error, and one with a file that does not build. All three have to be stopped. Then delete them.

### 8. Look after it

Who repairs it when the main branch is red? Rule: repair or take back within one hour. Unreliable tests leave the required list on the same day. Each month: time, cost, number of repeats.

## Done when

- A bad change was stopped, and you have seen it
- The same command gives the same result at home and in CI
- Rights are read-only, and every exception has a reason
- The usual run stays under ten minutes, or the reason is written down

## Common mistakes

- Starting it again until it is green.
- Special commands that exist only in the pipeline file.
- `latest` for images, tools and actions. Tomorrow something breaks that nobody has changed.
- Secrets in runs for changes from strangers.
- All checks in one job of 40 minutes, and the typing error appears at the end.
- Copying a pipeline from another project with everything in it.

## Files

| Open | When |
|---|---|
| [references/github.md](references/github.md) | Template for GitHub Actions, line by line |
| [references/speed.md](references/speed.md) | Cache, parallel, what runs when, cost |
| [references/failures.md](references/failures.md) | Only red in CI, random, no rights, main is red |
| [references/example.md](references/example.md) | From 38 to 7 minutes |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

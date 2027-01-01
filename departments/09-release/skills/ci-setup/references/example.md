# Example: from 38 to 7 minutes

*Made up, to show the way. The team and the numbers are invented.*

## The start

A web program, 9 people. One job, `ubuntu-latest`, no time limit, `permissions` not set. Checks are not required. 38 minutes. Each fifth run is red, and more than half of these by chance. The habit: "If it's red, press the button again."

## Measuring

| Part | Minutes |
|---|---|
| Install packages | 4 |
| Form and types | 2 |
| Small tests | 3 |
| Large tests in the browser | 24 |
| Build | 5 |
| **Sum** | **38** |

First answer to a typing error: after 6 minutes. To a broken build: after 38.

## The first thing: trust

In two weeks, 120 runs, 24 of them red. Causes:

| Cause | Number |
|---|---|
| Real mistake | 9 |
| Fixed waiting time in a browser test | 11 |
| Outside address not reachable | 3 |
| Machine without memory | 1 |

The three browser tests with waiting times were put aside with names and a date, and repaired within a week. The outside address became a stand-in. Only after that came the speed.

## The rebuild

1. One command: `npm run check`. Before, form was only checked in CI, with other settings than at home.
2. Two jobs: `quick` (form, types, small tests) and `slow` (build, browser), side by side.
3. Downloads saved: 4 minutes become 1.
4. 86 browser tests looked at. 70 of them checked rules which the small tests check too. 16 stayed: the most important ways. 24 become 3 minutes. All 86 still run at night.
5. Time limits: 5 and 15 minutes.
6. Rights read-only. One step had written comments into the pull request. Nobody read them: deleted.
7. Actions with commit ids, update each week.

| Job | Parts | Minutes |
|---|---|---|
| `quick` | 1 + 2 + 3 | 6 |
| `slow` | 1 + 3 (browser) + 3 (build with cache) | 7 |

Side by side, so the longer one counts: 7 minutes.

## The proof

Three pull requests made to fail:

| Broken | Expected | Seen |
|---|---|---|
| A small test | `quick` red | yes |
| Type error | `quick` red | yes |
| Import of a missing file | `slow` red | **green** |

The third one surprised everybody. The build script ended with `|| true`, added two years ago "for the moment". Taken out, tried again, red. Without this trial, builds would have gone on breaking in silence.

## Required

The owner set the rule for the main branch: pull request, both checks, also for admins. On the second day, an admin could not push directly, and complained. Exactly for this it was there.

## After a month

- Middle value 7 minutes, before 38
- Restarted without a change: 1 of 100, before 15 of 120
- Main branch red twice, 20 and 35 minutes
- Once at night a browser test turned red which no longer runs during the day. A real mistake. The way was important, and it moved back: now 17 run with each change

## What can be learned

- First trustworthy, then quick. A quick lottery is still a lottery.
- Most of the time was lost in tests that checked the same thing twice.
- The most important find came from the trial to break it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

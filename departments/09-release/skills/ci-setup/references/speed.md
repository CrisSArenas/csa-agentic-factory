# Quick and cheap

## First measure

Open ten normal runs, and write down: waiting for a machine, setup, installing, checks, build. Nearly always two parts take most of the time. Start there.

## What helps

| Measure | When | Attention |
|---|---|---|
| Save downloads | Always | The key contains the lock file, or you get old packages |
| Quick job first | Always | Typing errors after one minute and not after twenty |
| Side by side | Tests longer than 5 minutes | Each job installs again. More than 4 to 6 parts seldom pay off |
| Cancel old runs | Always for pull requests | Not for releases |
| Only affected parts | Repository with many projects | A mistake in the rule lets errors through. At night, run everything |
| Ready image | Installing takes minutes | Somebody has to keep it up to date |
| Larger machine | The processor is really busy | Costs more for each minute |
| Fewer large tests | Large tests take most of the time | See `test-audit` |

## What runs when

| Moment | Checks | Time |
|---|---|---|
| Each change | Form, types, small and medium tests, build, secrets | up to 10 minutes |
| After merging | The same, plus large tests | up to 30 |
| At night | All systems and versions, packages, load | no matter |
| Before the release | Exactly the thing that will be released | |

What runs at night needs somebody who looks at it in the morning. Otherwise leave it out.

## Saving: what is safe?

- Downloads of the package manager: yes, with the lock file in the key
- Results of a build: yes, if all inputs are in the key
- Installed folders from another system or version: no
- Anything secret: never. Others can read the cache

If something strange happens, empty the cache first. If it is gone then, a part was missing from the key.

## Combinations

Three systems times four versions are twelve runs. Ask what your users really have. Often this is enough: the newest and the oldest version on Linux for each change, the rest at night.

## Costs

Made-up calculation: 40 runs a day, 12 minutes each, 22 working days. 40 x 12 x 22 = 10,560 minutes each month. Half the time saves 5,280 minutes. But the larger part is the waiting: 40 x 6 minutes saved are 4 hours of people each day. Look up the current prices at your provider. Windows and Mac machines are often more expensive for each minute.

## Good messages

A red run has to say what is wrong within ten seconds:

1. The name of the job says what it checks
2. The error stands at the end, and not in line 3,000
3. Pictures, logs and reports of failed tests are saved, for a few days
4. The command for repeating it at home stands there

```yaml
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9  # v7.0.2
        if: failure()
        with:
          name: test-report
          path: report/
          retention-days: 5
```

Check before this that no keys or personal data are in the reports.

## Numbers to watch

| Number | Healthy |
|---|---|
| Middle time until the result | under 10 minutes |
| Runs that were started again without a change | under 2 percent |
| Main branch is red | under one hour |
| Red because of a real mistake | nearly all |

These limits are good starting points from experience, and no standard.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

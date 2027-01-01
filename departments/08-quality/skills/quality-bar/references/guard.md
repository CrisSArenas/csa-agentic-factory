# Guarding the bar

## Quiet ways around it

People and agents under pressure find the same ways. Usually without bad intent.

| Way | How you see it |
|---|---|
| Skip a test | `skip`, `xfail`, `only`, commented out |
| Delete a test | `factory gate --base main`, red lines in the difference |
| Raise the limit | Change to `QUALITY.md` or to settings |
| Silence the message | New `noqa`, `eslint-disable`, `@ts-ignore`, `# type: ignore` |
| Catch the error | `catch {}` or `\|\| true` in a script |
| Start it again until it is green | Number of repeats in CI |
| Exclude a folder | New entry in the ignore list |
| Weaken the check itself | Expected value adapted to the program |
| Go around it | Merged with special rights |

Count new silenced messages as their own line:

```bash
# new lines since main which switch off a check
git diff origin/main...HEAD \
  | grep -E '^\+[^+]' \
  | grep -cE 'noqa|eslint-disable|@ts-ignore|type: ignore|\.skip\(|xfail' || true
```

The limit is 0. If one is really needed: with a reason in the same line, and the owner says yes.

## Protection

1. `CODEOWNERS` for the bar, so that the owner has to approve changes. This has an effect only if the branch rule requires a review of the owners.
2. The check is **required** before merging, also for admins.
3. The rules come from the main branch. A change must not be allowed to weaken its own check.
4. Agents may not write to these files: a deny rule in the permissions, see `permission-audit`.

```
# .github/CODEOWNERS
/QUALITY.md            @OWNER
/.github/              @OWNER
/.factory/config.json  @OWNER
```

## Old debt

An old project has 1,300 messages. Two ways that work:

**Count down.** The limit is the number of today. Each change may lower it, and no change may raise it.

```bash
now=$(npx eslint . -f json | python -c "import json,sys; print(sum(f['errorCount'] for f in json.load(sys.stdin)))")
max=$(cat .quality/eslint-max)
[ "$now" -le "$max" ] || { echo "New problems: $now, allowed $max"; exit 1; }
```

**Only new lines.** Many tools can check only what has changed. Then the old code gets better wherever people work anyway.

Do not repair everything in one big change. Nobody can review it, and it breaks things.

## Exceptions

An exception is a loan, and not a present. It has five fields: line, place, reason, name, end. A small script reads the table, and fails on the day after the end. Nobody has to remember.

Too many exceptions for one line mean: the limit is wrong, or the work is missing. Both are decisions for the owner.

## Raising

| Value | Do |
|---|---|
| Better than the limit for 4 weeks | New limit: today's value with a little room |
| Exactly at the limit, many exceptions | Plan work, or lower it openly |
| Never failed in a year | Still needed? Break it once as a trial |

Lowering the bar is allowed. But openly, with a reason and a date, and never in the same change that would otherwise fail.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

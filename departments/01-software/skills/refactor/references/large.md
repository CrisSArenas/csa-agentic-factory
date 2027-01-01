# Large moves

Over dozens of files, several weeks, several people.

## The way

1. **Goal and sign.** "No file outside of `payment/` imports from `legacy/`." A command that counts: `grep -rl "legacy/" src | wc -l` -> 214
2. **Stop new ones.** A check in the pipeline: the number may only fall. From today on, nobody adds one
3. **Pattern.** Three places by hand, looked at by others. Write down how it goes
4. **Tool.** What a machine can do, a machine does: `ast-grep`, `jscodeshift`, OpenRewrite, `gofmt -r`, `libcst`, Roslyn. Not search and replace on text
5. **Portions.** 10 to 30 files, each portion alone releasable, by area, with its owner
6. **The last 5%** are the difficult ones. Plan as much time for them as for the first 80%
7. **Finish it.** Old one away, check turned into "0". Tell everybody

## With agents

A swarm fits well here: many equal places. Pattern from step 3 as the brief, three as a trial, then portions. Each one: changed files, checks, "no change in behavior". What does not fit to the pattern is **reported**, and not solved with fantasy. See `run-factory`, orchestrators.

## Disturbing nobody

- Small portions, merged on the same day
- Renames over everything: announced, early in the morning, by machine, ready in an hour. Everybody else: bring your branches in before
- Formatting: own commit, and its number into `.git-blame-ignore-revs`

## Where is it worth it?

Not where it is ugliest, but where it is ugly **and** often changed:

```
git log --since=1.year --name-only --pretty=format: | sort | uniq -c | sort -rn | head -20
```

The top ten of this list, compared with size. Old ugly code that nobody has touched for three years: leave it in peace.

## Proof

| Kind | How |
|---|---|
| Calculating | Old and new side by side, same inputs from production (without names), compare |
| Pages | Pictures before and after |
| Services | Traffic is copied to the new one, answers compared, old one counts |
| Speed | The same measurement before and after |

## When to stop

If after a third it has not become easier, where you have already done it. Say it. Bring what is there into a clean state: either back, or finished for one area. Half and half is the worst.

## Selling it

Not "technical debt". But: "Each new tariff costs nine days today. After two weeks of work, one." And then show it with the next tariff.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

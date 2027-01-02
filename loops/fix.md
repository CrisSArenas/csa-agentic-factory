# Fix loop

Repairs the project until all checks are green.

## Use it when

- Tests, types or the build are red, and the checks themselves are right
- An update of a package broke many small things
- You come back to a project that nobody has run for months

Not when people are affected right now. Then go back to the last good version first, see [something is down](../playbooks/outage.md).

## Run it

```
factory run fix --rounds 5 --minutes 30
```

Your checks come from `.factory/config.json`, quick ones first:

```json
{ "checks": ["npm run lint", "npm test"] }
```

## One round

1. The tool runs the checks and takes the first failure.
2. The `debugger` agent receives the real output and looks for the cause.
3. It makes the smallest repair, in a separate copy.
4. The tool runs the checks again, and looks whether tests were deleted or skipped.

## It stops when

Everything is green, the same failure appears three times, or a limit is reached.

## An example

```
round 1  npm run lint   41 problems, all from the new version of the linter
round 2  npm test       3 of 212 red: dates are one day off
round 3  npm test       212 green. Cause: the package now returns UTC
```

Three rounds, two real causes. In the review, the second one turned out to be a mistake in the program too, and not only in the tests. *Made up.*

## When it is stuck

| Sign | Usual reason | Do |
|---|---|---|
| The same failure three times | The test and the code want different things | Read the test yourself. Which of the two is right? |
| Each repair breaks something else | Two parts depend on each other in secret | `debugging` with a person, one cause at a time |
| It changes many files for one failure | It treats signs, not the cause | Throw it away. Write down what you believe, and begin again |
| Green here, red in the pipeline | Different versions or settings | The same command in both places: `ci-setup` |
| A test passes only sometimes | Time, order or network | Repair this test first. A loop cannot work with a coin |

## Good to know

- Skipping or deleting a test does not count. The loop sees it.
- Often the test is right, and the goal was unclear.
- Afterwards ask for one sentence for each cause. If there is none, it was luck.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

---
name: run-loop
description: "Lets an agent work in rounds until a command says it is good: building a story, repairing red checks, answering reviews, improving a number or doing upkeep, with limits, a protected check and a result that a person reads. Use for factory run story, fix, review, metric or upkeep, for overnight work, for optimizing speed, size or quality with a measurement, or when a loop runs in circles or cheats."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Run loop

A loop is patience for sale: try, measure, try again. It is wonderful when a command can tell good from bad, and dangerous when it cannot. Because an agent in a loop will find the shortest way to green. If the shortest way is deleting the test, it will find that too.

## When to use

- The work repeats, and a command decides
- Red checks shall become green
- A number shall get better: size, time, share of right answers, price
- Small upkeep from the board
- A loop that is stuck, or brings strange results

Not if only a person can judge: texts, looks, decisions. Then short rounds **with** them.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Writing the check, one round by hand | Starting: rounds, minutes, money |
| | Leaving it alone on a computer with secrets. First `sandbox-setup` |

The tool works in a copy of your code, on an own branch.

## Steps

### 1. Name the check

One command, exit code 0 or not, or one number. No check, no loop.

### 2. Try the check

By hand, twice: once it must **fail**, once it must **pass**. A check that is always green is the most expensive mistake here. For numbers: measure three times without changing anything. How much does it waver? Smaller improvements are noise.

### 3. Protect it

The agent may not change what measures it: tests, scripts, test data. `--protect "bench/*"`. The tool refuses the round otherwise.

### 4. What could it do to cheat?

Think for two minutes: skip tests, catch errors, recognize the test data, leave things out. Then add a second check that catches exactly this: "All 214 tests must still run", "pictures look the same".

### 5. Choose

| Loop | Until | Command |
|---|---|---|
| Story | Each task on the board passes | `factory run story` |
| Fix | Your checks are green | `factory run fix --rounds 5` |
| Review | An independent review has nothing more | `factory run review --base main --goal "..."` |
| Metric | A number reaches its goal | `factory run metric --metric "node size.js" --better lower --target 200 --protect "bench/*"` |
| Upkeep | Tasks with the word `upkeep` are done | `factory run upkeep` |

How each one works, and where it ends: [loops](references/loops.md).

### 6. Limits

Three to five rounds first. Minutes, and money. All loops stop also if the same problem comes three times.

### 7. Watch the first round

Most bad loops are visible in round one. Does it do what you thought? Does the check react?

### 8. Read the result

The difference, completely. Not only the green. For a number: does it hold, measured by yourself, with **other** data?

### 9. Accept, or throw away

Merge by you. Or delete the branch, without regret: it was only patience.

### 10. Write down what was tried

Also what did not help. The next one begins there.

## Done when

- It stopped for a reason that you can name
- You have read the changes, and measured yourself
- The check was not changed, or you know why

## Common mistakes

- Raising the limits when it is stuck. Change the way, or the brief.
- A number without a second check: small, and broken.
- One loop for five goals.
- Going to bed, before round one is over.

## Files

| Open | When |
|---|---|
| [references/loops.md](references/loops.md) | Setting up one of the five loops |
| [references/failures.md](references/failures.md) | Circles, cheating, noise |
| [references/example.md](references/example.md) | From 412 KB to 187, in a night |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

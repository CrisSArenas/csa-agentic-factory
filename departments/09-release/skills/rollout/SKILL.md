---
name: rollout
description: "Releases a risky change step by step: behind a switch, to few users first, with numbers that were fixed before and mean go on or stop, a way back that was tried, and a clean end where the switch is removed. Use when a mistake would reach many users, money or data, for large rebuilds, new providers, new AI models, or when a release cannot be tested completely beforehand."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Rollout

No test system shows everything. The question is only who finds out first: five colleagues, or all customers. A rollout in steps makes mistakes **small**. It works only if the stop signal was decided **before**. During the release everybody hopes, and hope finds a reason for going on.

## When to use

- Money, data, sign-in, or a part that everybody uses
- A rebuild that should not change anything
- A new provider, a new model, a new database
- Nobody can say how it behaves under real load

Small and easy to undo: `ship` is enough. Changes to tables: `schema-change`. Data platforms: `platform-migration`. It is broken now: `incident`.

## Safety first

The steps and each enlargement need the yes of the owner, or a rule that the owner has approved before. Never choose test persons whom it could harm. If people are treated differently (prices, loans, health), this is a question of law and ethics, and not only of technology. Ask.

## Steps

### 1. What could go wrong?

Three to five sentences, the worst first. For each: how would we **notice** it, and how quickly? What you cannot notice cannot be stopped by steps either.

### 2. Choose the form

Switch, small share, second environment, run in the shadow. See [forms](references/forms.md).

### 3. Separate release and switching on

Bring the code out first, switched off. Then nothing happens. Later switch it on for the first ones. Two small events instead of one large one.

### 4. The way back

It has to work in minutes, without building, and for data that has come in between. **Try it**, in the test system and with the first step.

### 5. Numbers

Two to four: errors, speed, the main thing users do, and one for the worst thing from step 1. Write today's value, the go-on value and the stop value. Compare new with old **at the same time**, and not with last week. See [numbers](references/numbers.md).

### 6. The plan

| Step | Who | At least | Go on if | Stop if |
|---|---|---|---|---|
| 0 | Nobody, code is out | 1 day | As before | Anything different |
| 1 | Team | 1 day | Main tasks done by hand | Any wrong result |
| 2 | 1 percent | 1 day | Errors as with the old one | Twice the errors, any lost data |
| 3 | 10 percent | 2 days | The same | The same |
| 4 | 50 percent | 2 days | The same, and load | Speed 20 percent worse |
| 5 | All | 1 week | | |

Your values, not these. At each step, somebody is there who can stop.

### 7. Go

At each border: look at the numbers, write down the decision with the time. At a stop value **go back first**, and then think. Nobody has to ask for permission to stop.

### 8. Finish

All users, one week calm. Then take out the switch and the old way, with a date which is fixed today. Until this has happened, the rollout is not finished.

## Done when

- Each step was decided by numbers, with the time and the name
- The way back was really gone once
- The switch and the old code are gone, or have a date and an owner

## Common mistakes

- Stop values invented during the release.
- "1 percent for ten minutes": nobody was there in this time.
- Only averages. One country is completely broken.
- The old version cannot read the new data.
- 50 percent for three months. Now there are two products.
- The switch itself was never tried in the position "off".

## Files

| Open | When |
|---|---|
| [references/forms.md](references/forms.md) | Switch, share, two environments, shadow |
| [references/numbers.md](references/numbers.md) | Choosing values, how long to wait |
| [references/failures.md](references/failures.md) | Few users, unclear numbers, stuck, pressure |
| [references/example.md](references/example.md) | New payment provider, stopped at 10 percent |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

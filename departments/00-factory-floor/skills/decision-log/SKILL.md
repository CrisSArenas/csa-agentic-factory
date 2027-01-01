---
name: decision-log
description: "Writes down choices that are costly to change, with the reason, the facts behind it, the options that lost, and what would change it, so that nobody has to guess or discuss it again. Use after choosing a technology, form of data, limit, supplier or rule, when somebody asks 'why is it like this', when the same discussion comes back, or before overturning an old decision."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Decision log

Code shows **what** was decided. Never why. Half a year later somebody finds a strange limit of 2,000 pixels, believes that it is a mistake, and repairs it. Then comes the reason again, this time as a fault. Six lines would have prevented it.

## When to use

- The choice would be costly to change
- Somebody new would ask: "Why on earth is it like this?"
- The same discussion for the second time
- You deviate from what is usual
- You want to overturn something old: first read why it was so

Not for everything. What the code explains by itself, or what one can change in an hour, does not belong here.

## Safety first

The log is read by everybody, also later and outside. No names with blame, no salaries, no secrets, no weak points that are still open.

## Steps

### 1. One sentence, in the present tense

"We store all times in UTC." Not: "It was discussed if ..."

### 2. The reason, with facts

What was known on this day? With numbers and source: "Customers in 9 countries. Two faults in March by time zones."

### 3. What lost

Each option in one honest line: what would have been good about it, and why not. Who reads it later will propose exactly these.

### 4. The price

Each decision costs something. "Each display must convert." Whoever writes no price has not thought to the end.

### 5. What would change it

"Look again if we only have customers in one country", or a date. Then it is no dogma.

### 6. Who, when

Date, and who decided it. For large ones: who was asked.

### 7. Save it

```
factory board decide "We store all times in UTC" --why "9 countries, two faults in March. Price: each display converts."
```

Small ones so. Large ones as an own file, `docs/decisions/0014-times-in-utc.md`, with the [template](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/templates/DECISION.md). In the same pull request as the change.

### 8. Put a hint where one stumbles over it

At the strange place in the code, one line: `// 2000 px: see decision 0014`.

### 9. Changing

New entry, that names the old one: "0031 replaces 0014, because ...". In the old one only: "replaced by 0031". History is not rewritten: it explains why others did it well with what they knew.

### 10. Look at it again

Twice a year, ten minutes: where has the reason gone away?

## Done when

- Somebody who was not there understands it in a year, without asking
- The losing options and the price are there
- The next person who wants to change it knows what to look at

## Common mistakes

- Everything is written down, and nobody reads it. Ten to thirty in a year for a project.
- Only what, no why.
- The reason is "best practice".
- Written three weeks later: then it is a justification.
- Old entry changed, because it is embarrassing.

## Files

| Open | When |
|---|---|
| [references/writing.md](references/writing.md) | Small or large, how to decide well, examples |
| [references/failures.md](references/failures.md) | The log does not help, or is fought over |
| [references/example.md](references/example.md) | A limit that was nearly "repaired" |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# The review afterwards

## Why without blame

If people are punished, next time you hear it later. The question is not "who did it?", but: **"why did it look right at this moment, and why did nothing catch it?"** Names do not belong in the text, roles do.

When: within five working days, 45 minutes, with those who were there. The timeline is ready before.

## Template

```markdown
# Checkout down, 2027-01-12

**In two sentences:** ...
**Harm:** 31 minutes, about 120 orders not placed, no data lost.
**Level:** 1

## Timeline (UTC)
| Time | What |
|---|---|
| 10:18 | Version 5.2.0 goes out |
| 10:20 | First error |
| 10:24 | Alarm |

Begun -> noticed: 4 min.  Noticed -> limited: 27 min.  Limited -> clean: 1 day

## Chain
- What started it?
- What made it possible?
- Why did no check catch it?
- Why did we not notice it earlier?
- Why did it take so long?

## What helped
## Where we were lucky

## Improvements
| # | What | Kind | Owner | Until |
|---|---|---|---|---|

## Open questions
```

## The chain

Do not stop at the first answer. Made-up example:

1. Why could nobody pay? The setting for the payment address was empty.
2. Why was it empty? It was renamed, and only changed in the test system.
3. Why did the program start anyway? It does not check its settings.
4. Why did the tests not see it? They set the value themselves.
5. Why 27 minutes? Nobody knew who may go back to the old version.

Five answers, and for each a different improvement. "The colleague forgot it" would have been none of them.

## Good improvements

| Strength | Kind | Example |
|---|---|---|
| Strong | Is no longer possible | Program refuses to start without the setting |
| Medium | Gets noticed early | Check in the pipeline, alarm after one minute |
| Weak | Somebody has to think of it | Checklist, training, "be more careful" |

Three to five, at least one of them strong. Each has a person, a date, and stands in the usual task list. After a month, check: done? Otherwise the review was only theater.

## Where we were lucky

The most valuable question. "It was Tuesday at ten and not Saturday night." "Jo happened to know the old system." This is where the next incident comes from.

## Small incidents and near misses

Ten lines are enough: what, why, what we change. Nobody was harmed, but it was close: this is the cheapest teacher. Write down these too.

## Look at all of them together

Each quarter: which kinds repeat? Which improvement was never finished? How long until we notice, and until we limit? One incident is a story. Ten are a pattern.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

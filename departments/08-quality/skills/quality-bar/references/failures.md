# When the bar does not hold

## Nobody cares about it

Then it is not connected to anything. A file without a required check is a poster. Make one single line required, the most important one, and keep it green for two weeks. Then the next one.

## Everything is red on the first day

The limit was a wish. Set each value to what you measure today. The bar must pass on the main branch, or people learn from the start that red means nothing. See old debt in [guarding](guard.md).

## It takes too long

| Measure | Usual gain |
|---|---|
| Quick checks first, stop at the first red | Answer in one minute instead of ten |
| Save downloads | Minutes for each run |
| Side by side | Half or less |
| Slow ones to the night | The rest becomes quick |
| Delete double tests | See `test-audit` |

Limit for the run before merging: ten minutes. What takes longer goes into the night, and somebody has to look at it in the morning. Name who.

## The number improves, and the product does not

People do what is counted. Signs: many tests without checks, files split at 299 lines, messages silenced. Ask: what did we want to protect? Measure closer to the harm. Replace "coverage 80 percent" with "these eight deliberate mistakes are noticed". And never use these numbers to judge people.

## It is random

A check that gives two answers to the same question has to leave the required list on the same day, with an owner and a date. Otherwise people learn to start it again, and this habit then counts for all the others too.

## Emergency

Production is down, and the bar is red because of something else. Decide this before it happens:

1. Who may go around it? Two names.
2. What is always checked, even then? Build and secrets, for example.
3. What happens afterwards? Within one working day, the change runs through the normal bar, and the reason is written down.

An emergency way that is used each week is no emergency way.

## Agents fight against it

An agent is told "make it green", and it changes the test. This is a mistake in the order. Write: "All checks must pass. You may not change checks, limits or tests. If you believe that one is wrong, stop and say why." And lock the files. A rule in text alone is a request.

## The teams want different things

One bar for everybody is either too low or too high. Make a small common part: secrets, known holes, tests pass, can be built. Everything else is decided by each project. Let nobody lower the common part alone.

## The outside tool changed

After an update, the check finds 80 new things. Fix the version of each tool, and raise it in its own change. Then the new messages are visible, and do not block somebody who changed a text.

## Nobody knows why a line is there

The column "why" is empty. Look for the commit. No reason found: switch it off openly for a month, and look for what happens. Rules without a reason cost the good ones their respect.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# When the next one is stuck anyway

## A. Typical gaps

| What they ask on the next morning | Was missing |
|---|---|
| "Which branch?" | Changed |
| "How do I start it?" | The command, with everything that must run before |
| "Is this red one normal?" | Known reds, with the reason |
| "Why not simply with X?" | Tried, failed |
| "Who has said yes to this?" | Decision, and by whom |
| "Is the flag on?" | Outside of git |
| "What is T-07b?" | Your own abbreviations |

Collect such questions. After three handoffs you know which line you always forget.

## B. The state was not true

"All tests are green", and three are red. Since when? Mostly written before the last change. So: first the last command, **then** the sentence. And with a time.

## C. Too long

Three pages. The next one reads the first half. Cut: history away, explanations into a decision entry, details to the place in the code. Goal, state, next step must fit onto one screen of a phone.

## D. Too kind

"Everything is going well, only small things are open." And then it turns out that the whole way does not work. Write the worst thing **first**: "The library cannot do files above 2 GB. Two days of work are probably lost."

## E. The guess became a fact

Note 1: "It is probably the cache." Note 2: "The cache must be repaired." Note 3: three days of work at the cache. So "Believe" is its own line, and the next one begins by testing it.

## F. Handed over too late

The conversation was so long that important things were already gone when the note was written. Signs: you ask for the second time, you no longer know why, files must be read again. So: write a short state after each finished part, and not only at the end.

## G. Nobody has taken it

The note was written, and lay there. To **whom**? Name, and a yes: "I have it." Until then, you still have it.

## H. Between night and day, between countries

Same form each day, same place, same time. Four lines are enough: what is ready, what runs, what bites, what you decide. Whoever takes over repeats the next step in their own words.

## I. The secret in the note

"Password for the test system: ..." Out, change it, name the place. `secret-sweep`.

## J. Not ready, and called ready

To be allowed to stop, one writes "done". The next one builds on it. Better an honest "60%: reading works, writing is missing completely" than a false "done, small finishing touches".

## K. By situation: what must not be missing

| Situation | Most important line |
|---|---|
| End of a long chat with an agent | State with a command, files, what failed |
| From one specialist to the next | What was agreed (forms, names), what may not be touched |
| In the middle of an outage | What was changed in production, when, and how it goes back |
| Before holidays | What comes in these weeks by itself: certificates, dates, people who will call |
| Somebody leaves the company | Accesses, accounts in their name, things that only they do, each month and each year |
| A project rests for months | How one starts it again. Try it once on an empty computer |
| To a customer or other team | What they can do by themselves, and whom they ask |

## L. Nobody has asked the one who goes

An hour together is worth more than ten pages: they show, you do it, they only watch. What you then ask goes into the note. In this order, and not: they talk for an hour, and you nod.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Six ways of working together

## Pipeline

One after the other, each takes the result of the one before: search -> plan -> build -> review.

- **Good** for everything with a clear order.
- **Look at:** mistakes wander through. So a check after each station, and back to the station that made it.
- Hand over by **file**, and not by a story.

## Panel

Three to five look at the same thing, without knowing of each other: safety, speed, readability, view of the user.

- **Good** for reviews, and decisions that are hard to undo.
- Each one has an **own** question. Three times "review this" brings three times the same.
- Then somebody puts it together: what do several say, what contradicts, what is proven? A find without proof is a guess, also if three have it.

## Arena

Two to four build the same thing in different ways. A measure decides.

- **Good** if the way is really open, and the result can be measured: speed, size, share of right answers.
- The measure and the test data are fixed **before**. The competitors do not know the last part of the data.
- Dear: N times the price. Only for the heart of something.
- Take the best, and look into the others: often one has one good idea.

## Swarm

Many equal tasks: 200 files, 60 pages, 900 tickets to sort.

- One by hand as a pattern -> three as a trial -> look -> the rest, 3 to 5 at once.
- A check by machine for each one. By eye only samples: 5 to 10%.
- List with the state of each one. What fails twice goes to a person, and does not stop the others.

## Crew

A lead and specialists, over hours or days. The lead plans, gives out, checks. This is the normal form of this factory.

- Board as the only truth. Somebody new could take over at any time.
- Short rounds: two or three tasks, join, look, plan anew.

## Factory line

Tickets arrive, agents take the next one that is ready.

```
factory run line --agents 3 --minutes 60
```

- **Good** for many small things of a known kind.
- Only tickets with files, check and risk. "Something is strange" does not belong here.
- Each result waits for a person, before it is merged. So never more than this person can read on a day. Five good ones are better than 40 unread.

## Which one?

| Question | Yes |
|---|---|
| Is the next step impossible without the last? | Pipeline |
| Do I want to know if something is right? | Panel |
| Do I want to know which way is better, with a number? | Arena |
| Is it 30 times the same? | Swarm |
| One goal, different parts? | Crew |
| No end, always new ones? | Line |

Mixtures are normal: a crew whose reviews are a panel. But not three forms in one sentence. Begin with the simplest.

## What does it cost?

Roughly, in tokens, against one agent alone: pipeline 1.5 to 3 times, panel + 1 for each voice, arena N times, swarm like the sum of the tasks, crew 3 to 6 times. What it must bring: time, or safety, or quality that one can see. If you cannot say which of the three: one agent.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

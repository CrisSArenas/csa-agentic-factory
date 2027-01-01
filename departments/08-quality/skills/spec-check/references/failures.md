# When the spec check gets difficult

## There is hardly any spec

One sentence in a ticket, or a talk in the hallway. Do not stop, and do not invent. Write down the promises you believe were meant, at most ten, and send them to the owner: "Is this what you expected? Please cross out and add." This takes them five minutes, and it is often the first real spec. Only then check.

## The spec contradicts itself

Put both sentences side by side, with their places. Say what each would mean for the user. Propose one. Do not choose quietly, because whichever you take, somebody will rely on the other one.

## The spec is old

| Case | Do |
|---|---|
| The product was changed on purpose, and a decision exists | Update the spec, name the decision |
| The product was changed, and nobody knows why | "different". The owner decides |
| The spec describes something that was given up | Cross it out, with the date |

Never check against a version that nobody believes in any more. First ask which version counts.

## "That was never ordered" and "but it was clear"

A classic dispute at acceptance. Separate three things:

1. **What is written?** Quote it with its place.
2. **What would anybody expect?** Such as: saved data is still there tomorrow.
3. **What is a new wish?** Good idea, own task, own decision about time and cost.

Your part is to sort. The decision about 2 and 3 belongs to the owner. With a contract and money, you give the facts, and not a legal opinion.

## Something is better than the spec

The builder found a better way. This is "different", and not "met". Praise it, show both to the owner, and let them decide. If they agree, the spec is changed. Otherwise, the next person will "repair" it back.

## Many extras

Extras come from good intentions: one more option, one more export. Each one costs care, tests and explanations. Ask for each: who uses it, who looks after it? Without an answer, propose to take it out. Extras that touch rights, data or packages are named at the top of the report.

## Everybody says it is done

Pressure often comes with the sentence "these are only details". Do not argue about the word "done". Show the table. The owner may accept it with open points: then these stand there with a name and a date. What you never do is turn "missing" into "met" because a date is near.

## The check takes too long

Check the promises with the largest harm first, and stop when the time is over. Report "checked 1 to 12, not checked 13 to 31". Next time, build the proof while building the feature: one test for each promise, with the number in its name.

## The agent reports everything as done

Agents like to repeat the order as a result. Take away the report, and work only with the spec and the product. Ask for a place and a command for each promise. Look especially for placeholders, for invented sample data in the real way, and for buttons that do nothing.

## After the check, it changed again

Then your result is out of date for the parts that changed. Use the numbers: which promises does the new change touch? Repeat only these.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

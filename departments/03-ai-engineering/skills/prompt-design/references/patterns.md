# Patterns

## Take out (extract)

```
Read the delivery note between <note> tags. It was scanned, letters can be wrong.
Give for each line: article number, amount, unit.
Article numbers always have the form AA-1234. If a sign cannot be read, write the line
as it stands into "unreadable". Do not complete it: a wrong number orders the wrong part.
```

Plus schema. Let it give the **place** too ("line 7"), then code can check whether the number really stands there. This finds inventions for almost no money.

## Sort (classify)

- Name for each class, one sentence, **border** to its neighbor: "Complaint: something is wrong. Question about a repair that has not been agreed: not a complaint"
- "other" exists, and is counted. Above 10%: a class is missing
- Several can be right? Then a list
- More than about 20 classes: in two stages

## Judge

One question, yes or no, reason before the verdict. See `evals`, graders.

## Write

Give: for whom, what they shall do afterwards, facts, length, a real good example, and what must **not** be in it. Facts only from the list: "If something is missing, write [MISSING: price]." Code searches for `[MISSING`.

## Summarize

"What for?" is missing in most prompts. "For the doctor who takes over in 5 minutes: what is acute, what was given, what is still open." Completely different from "summarize".

## Several steps

| One prompt | Several |
|---|---|
| Steps need the same knowledge, little text | Each step has its own check |
| | Different models or prices |
| | One part must be independent (the checker does not see the reasoning) |

Example: take out facts -> code checks them -> write -> second one checks each sentence against the facts. Faults are found where they arise. Price: more calls, longer.

## Long inputs

Cut it at the sections, handle them side by side, put together. What goes beyond a border (page 3 refers to page 40)? Give each part the list of contents.

## Conversation

System prompt: who, goal, limits, tone. Not every possible case. State (what do we know already?) is given by the program each time as data: the model does not have to remember it. And: when does it hand over to a person, with which words?

## With facts from outside

Order: instruction, pieces with number and source, question. "Answer only from the pieces. Behind each statement the number. If it is not in there, say so, and say what you have searched." See `rag`.

## Hostile inputs

Text from outside can contain orders. Prompt helps a little. Real protection: the model may **do** little, and the result is checked. `injection-test`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

---
name: interview
description: "Finds out what is really wanted before anything is built, with few good questions, each with a suggested answer, and a read-back that the owner confirms. Use when a request can be read in two ways, names a solution but not the problem, when goals of several people differ, before a large or costly piece of work, or when the last result was 'not what I meant'."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Interview

People ask for solutions, because they have already thought about it. "I need an export" means: "Each Monday I copy 200 numbers by hand." Who knows the second sentence can build something better than an export. The goal of an interview is not a long list of wishes. It is being able to **guess the next answer**.

## When to use

- Two people could read the request and build different things
- It names a solution, and not the problem
- Several people want something, and it does not fit together
- A large piece of work, before the first hour
- "That is not what I meant" was said

Not for facts that stand in code, documents or earlier decisions. Look them up. Each question that you could have answered by yourself costs trust.

## Safety first

Asking is free. Be careful with what you write down: names, salaries, health, and things that were told in confidence do not belong into a spec.

## Steps

### 1. Read first

Code, documents, board, decisions, old tickets. Ten minutes. Then you ask better, and fewer.

### 2. Write your guess

Goal in one sentence, and how sure you are, in percent. Below 70%: ask. Above 90%: read it back, and begin.

### 3. List what is open

Only what would change the work. For each: what would I do differently if the answer were A or B? Nothing? Strike it out.

### 4. Order

Questions whose answer decides others come first. "For whom?" before "which colors?".

### 5. Ask at most three, each with a suggestion

> "Who uses it: only your team, or customers too? I would take only your team for the first version, because then we need no new login."

So a "yes" is enough. Kinds of questions: [questions](references/questions.md).

### 6. Ask for the last time

Not "how should it be?", but: "Show me how you did it last Monday." What really happened is worth more than wishes.

### 7. Listen for three signs

- Numbers that are missing: "often", "many", "fast" -> how many last week?
- Words that two people use differently: "customer", "closed", "active"
- A sentence with "actually", "only", "somehow". Behind it often lies the real thing

### 8. One uncomfortable question

"What would make you say that it was not worth doing?" And: "What happens if we do nothing?"

### 9. Read it back

```
Goal:          one sentence
For whom:      the real user
Today:         how it is done now, how long it takes
Done when:     2 to 5 things that one can check
Not included:  what we leave out
Assumptions:   what we take as true
Decides:       who says at the end: yes, that is it
```

Ask for a **clear yes**, also to what is left out.

### 10. Stop

When you can guess the next answer rightly. Not when the list is empty. Mostly after one to three rounds.

## Done when

- The owner has said yes to the read-back, also to "not included"
- You have predicted one answer rightly
- What stays open is named, and becomes the first task of the plan

## Common mistakes

- Ten questions at once. The first two are answered.
- Questions without a suggestion: you give your work back to the owner.
- "Sounds good" taken as a yes, when nothing exact was said.
- Only talking with the person who pays, and not with the one who uses it.
- Asking until everything is clear. Some things one only learns with a first version.

## Files

| Open | When |
|---|---|
| [references/questions.md](references/questions.md) | You look for the right question |
| [references/failures.md](references/failures.md) | Answers do not help, people disagree |
| [references/example.md](references/example.md) | "I need a dashboard" |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

---
name: ai-threat-model
description: "Finds how an AI feature or agent could be turned against its users before it is built: what strangers can write into it, what it knows, what it can do, where its output goes, the dangerous combination, and protections outside the prompt with an owner and a test. Use for a new chatbot, agent, RAG system, tool, data source or autonomy level, or when somebody asks whether an AI feature is safe."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AI threat model

A model cannot reliably tell apart what is **text to work with** and what is an **order**. Whoever can put text in front of it can try to steer it. This will not go away with the next version. So the question is never: "Will it let itself be tricked?" Assume yes. The question is: **what can it do then?** With this question one finds in an hour what is really dangerous, and mostly the answer is to take something away.

## When to use

- New AI feature, agent, search over documents
- It gets a new tool, a new source, more freedom
- "Is that safe?"
- After an incident, for the next version

Normal software without AI: `threat-model`. Trying attacks: `injection-test`, `ai-redteam`. Rights in depth: `permission-audit`.

## Safety first

Thinking and drawing is free. Do not try anything on a live system here. The finished list shows where it is weak: few readers.

## Steps

### 1. Draw five boxes

```
who writes to it -> what it reads -> [ model ] -> what it can do -> where output goes
                     what it knows ->
```

For each arrow: from whom, with whose rights?

### 2. Mark strangers

Each text that somebody can write whom you do not control: users, mails, pages, files, comments, names of products, pictures, results of tools, code of packages. Mostly more than one believes.

### 3. The dangerous three

| | |
|---|---|
| A | It sees **private** things |
| B | It reads text of **strangers** |
| C | It can send something **out**: mail, link, picture address, tool, page |

All three: assume that data can be stolen. **Take one away.** That is worth more than all filters.

### 4. What can it do that cannot be undone?

Pay, send, delete, publish, give rights, run code.

### 5. Write sentences

"Somebody who can send us a mail could make the assistant forward other mails, so that customer data gets out." Who, how, harm. For each arrow. [Questions](references/questions.md).

### 6. Sort

Harm x how easy. The first five count. The others onto a list.

### 7. Protect, in this order

1. Take away: tool, data, source
2. Narrow: rights of the user, allowed receivers, limits, in **code**
3. Person before it
4. Separate: one reads, the other one acts
5. Notice: log, alarm, switch
6. Prompt, filter. Help, and count as nothing alone

[Protections](references/protections.md).

### 8. Owner and test

For each of the five: who, until when, and how does one **see** that it holds? This becomes the order for `injection-test`.

### 9. What remains

Written down, accepted by somebody with a name.

### 10. Look again

With each new tool, source, or right. Not once a year.

## Done when

- The picture exists, and the builders say "yes, like that"
- Each of the first five has a protection outside of the prompt, an owner, a test
- The dangerous three do not meet, or somebody has signed for it

## Common mistakes

- Thinking only of the chat window, and not of the PDF.
- 60 risks from a list, none repaired.
- "We have a system prompt that forbids it."
- Thinking only of evil users, and not of users as **victims**.
- Forgetting memory: a planted sentence works for weeks.

## Files

| Open | When |
|---|---|
| [references/questions.md](references/questions.md) | Going through the boxes |
| [references/protections.md](references/protections.md) | What helps against what, and how much |
| [references/failures.md](references/failures.md) | The model was useless, or something was overlooked |
| [references/example.md](references/example.md) | An assistant for the mailbox |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

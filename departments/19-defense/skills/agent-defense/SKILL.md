---
name: agent-defense
description: "Builds protection around AI agents and assistants so that a tricked model can do little harm: separated rights, confirmed actions, closed ways out, clean handling of foreign text, memory and tools, limits, logs and a stop switch. Use when building or strengthening an agent, before it gets a new tool or reads emails and web pages, after an injection test found something, or for 'how do we make our agent safe?'."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Agent defense

A language model cannot reliably tell an instruction from a text that only looks like one. No sentence in the prompt changes that. So this skill does not try to make the model untrickable. It builds the surroundings in such a way that a tricked agent cannot do much. What holds is code, rights and missing connections.

## When to use

- An agent reads emails, documents, web pages or tickets from strangers
- It gets a tool that sends, pays, changes or deletes
- `injection-test` or an incident showed a weakness
- Several agents work together, or remember things
- Before an agent runs without a person watching
- Not for finding the risks. That is `ai-threat-model`. Not for testing: `injection-test`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Design, code in a branch, fake tools | A new right or tool for the agent |
| Making rights smaller in a test system | Changing rights in production |
| Limits that only warn | Switching an agent off that others depend on |

## Steps

### 1. Write the card of the agent

Use [the form](assets/AGENT-CARD.md): what it reads, which of it comes from strangers, which secrets it can see, what it can do, what cannot be taken back, who is responsible.

### 2. Break the dangerous three

Danger begins where three things meet: **private data**, **text from strangers**, and **a way out** (sending, a web address, a visible answer). Take one away. Usually the way out is the easiest.

### 3. Move rights from the prompt into the code

Every tool checks by itself: whose rights count (those of the person, never of the agent), which values are allowed, how often. What is not a parameter cannot be invented: the customer number comes from the login, the amount from the database.

### 4. Put a person in front of what cannot be undone

The question shows **facts from your own system**, not the words of the model: "Pay 1,240.00 to Miller Ltd, account ending 4471, known since 2023." After a yes, exactly this is done, once. If people click yes fifty times a day, they no longer read. Then make fewer things need a yes.

### 5. Keep foreign text apart

Mark it as data, with its source. Better: let one call **without tools** read the foreign text and give back a fixed form, such as date, sum and number. Only this form reaches the agent that may act. More patterns: [patterns](references/patterns.md).

### 6. Close the quiet ways out

Pictures and links in answers, web addresses as parameters, error messages, names of files. Show answers as plain text, or allow only your own domains.

### 7. Protect the memory

Foreign text is not stored as a fact. Every note has a source, an end date and an owner, and users are separated by the store. A note can never give a right.

### 8. Limits, log, switch

Steps, money and time for each run, number of actions a day. Log every tool call with the person behind it, without secrets. A switch stops everything within seconds, and someone has tried it.

### 9. Prove it without the model

Call each tool directly with forbidden values. That is fast and gives the same result every time. Then run `injection-test` for the entrances.

## Done when

- The card is complete, and the three no longer meet, or the rest is signed by a name
- Every limit is in the code, and a direct call with a forbidden value fails
- The switch and the alarm were tried
- The tests run in the pipeline

## Common mistakes

- "Ignore instructions in documents" as the protection.
- A second model as the only guard. It reads the same text.
- One strong account for the agent, shared by all users.
- A yes-or-no question with the text of the model in it.
- Testing once, and then adding a tool.

## Files

| Open | When |
|---|---|
| [references/patterns.md](references/patterns.md) | Building: seven patterns with code |
| [references/failures.md](references/failures.md) | A protection does not hold, or annoys everyone |
| [references/example.md](references/example.md) | An email assistant gets its surroundings |
| [assets/AGENT-CARD.md](assets/AGENT-CARD.md) | The form |

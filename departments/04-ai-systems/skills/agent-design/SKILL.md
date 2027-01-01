---
name: agent-design
description: "Designs one agent that finishes a real job: whether an agent is needed at all, the job with examples and refusals, the loop, few tools, instructions, limits in code, proof of its own work, stopping and asking, and a trial in which every step is read. Use for building a new agent, when an agent loops, gives up, claims success or does too much, or to choose between a fixed chain and an agent."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Agent design

An agent is a model that chooses the next step itself, in a loop, with tools. That is a strength where nobody knows the steps beforehand, and a weakness everywhere else. Agents do not fail because the model is stupid. They fail because the job is vague, because the tools give strange answers, because nobody says when it is **finished**, and because nobody has read what it really does. So: small job, good tools, hard limits, proof.

## When to use

- A new agent
- It goes in circles, gives up, says "done" and it is not
- Chain or agent?
- It does more than it was asked to

Several agents: `multi-agent-design`. Its tools: `tool-design`. Full window: `context-budget`. With which framework: `agent-frameworks`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Building with reading tools and test data | First tool that changes something real |
| | Running without somebody watching, higher limits |

Everything that the agent reads can contain orders. What it may **do** decides what an attacker can do.

## Steps

### 1. Agent at all?

Can you draw the steps? Then write a program that calls a model at two places. [Forms](references/forms.md). Cheaper, faster, and can be tested.

### 2. The job

One sentence. Three examples with the finished result. One thing that it refuses. One that it hands over to a person. "Helps users" is no job.

### 3. Finished when?

Something that one can check from outside: ticket has state "closed", tests are green, file has 12 lines. Not: "when the agent thinks that it is done".

### 4. Tools

Three to seven. Reading first. Each has a clear job, good errors. Would a person finish the job with exactly these?

### 5. Instructions

Who and what for, what good means, how to decide when two things collide, when to ask, when to stop. Goals and reasons, and not each move. [Instructions](references/instructions.md).

### 6. Limits in code

Steps, time, money, repeats, places, amounts. Around the agent, and out of its reach.

### 7. Proof

After each change it looks at reality: run, count, read again. And at the end, **code** checks the sign from step 3.

### 8. Stuck

Same call three times, no progress for N steps: stop, and say what is known and what is missing. An honest "no" is a good result.

### 9. Ten real jobs

Read **each** step. Where does it go wrong first? Mostly tool or job, seldom the model. Mend that, again.

### 10. Cases, watching, small start

Ten become the first cases for `evals`. Trace: `agent-tracing`. First draft, then small actions, then more.

## Done when

- The card (below) is filled, each limit was reached on purpose
- 10 real jobs read, mistakes grouped, the largest one is gone
- Success is decided by code or a person, and not by the agent
- It can be stopped, in the middle, without damage

| Card | Example |
|---|---|
| Job | Finds out why a parcel is late, and writes a draft |
| May read | Orders, carrier, this customer |
| May do | Write a draft. Nothing else |
| Asks | Lost, above 200, angry customer |
| Stops | 15 steps, 2 minutes, 0.30 |
| Finished | Draft with parcel number and a source for each date |

## Common mistakes

- 25 tools on the first day.
- An agent for something with four fixed steps.
- It judges its own work, and is satisfied.
- Limits only in the text.
- Trying three times, and then "it works".

## Files

| Open | When |
|---|---|
| [references/forms.md](references/forms.md) | From one call to an agent: which form? |
| [references/instructions.md](references/instructions.md) | Writing instructions, asking, stopping |
| [references/failures.md](references/failures.md) | Loops, gives up, lies, does too much |
| [references/example.md](references/example.md) | Late parcels |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

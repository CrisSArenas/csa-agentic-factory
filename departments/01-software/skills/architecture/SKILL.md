---
name: architecture
description: "Decides the shape of a system from needs with numbers: parts, owners of data, borders, what happens on bad days, and which choice can wait. Use when starting something new, before splitting a service, changing the main database or framework, when a system can no longer be changed without fear, for a design review, or when somebody proposes microservices, events or a rewrite."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Architecture

Architecture is the sum of the decisions that are **hard to change later**. There are fewer of them than one thinks: who owns which data, where the borders are, what must never be lost. Everything else may be wrong today and better tomorrow. So decide these few with care, and leave the rest open on purpose.

## When to use

- Something new, before the first code
- A choice that is hard to take back: data store, splitting, main framework, form of events
- "Nobody dares to touch this part anymore"
- Somebody proposes services, events, or to write everything new
- A look at the design of others

For one cloud: `aws-architecture` and its sisters. Form of an interface: `api-design`. Only tidying up: `refactor`.

## Safety first

Thinking, drawing and trying is free. A decision that others must live with for years gets a yes of the owner, and stands in the `decision-log`.

## Steps

### 1. Needs, with numbers

Users, requests in the busiest minute, data now and growth, answer time, how much may be lost, how long may it be away, budget, **how many people will care for it**, laws. Guesses are fine, marked as such. Most systems are smaller than one believes.

### 2. What may never happen?

"Money booked twice." "Patients mixed up." Two or three sentences. They form the design more than all wishes.

### 3. Who owns what?

For each piece of data **one** owner: one place that writes and decides what is right. Others ask, or get copies that may be a little old. Two owners are the most frequent cause of later pain.

### 4. Simplest form first

One program, clear modules inside, one relational database, a table as a queue. This carries most companies further than they think. What speaks for more: [shapes](references/shapes.md).

### 5. Borders

Cut where things change for **different reasons**, and by different people. Inside much talk, across little. A border has an entrance, and nobody reaches around it, also not by SQL into the tables of the other.

### 6. Draw it

At most ten boxes. At each arrow: what goes over, how often, what if the other one is silent?

### 7. Walk through bad days

One part is gone. Ten times the load. Wrong data come in. Somebody attacks. Somebody deletes everything. A supplier stops. For each: what does the user see, what happens by itself, who does what? Details: [bad days](references/bad-days.md).

### 8. What can wait?

Write down what you do **not** decide now, and what will tell you that it is time: "Own service for search, when more than a million articles."

### 9. Thin path

Build one way through all boxes, really running, before the boxes are filled. It shows in days what a drawing hides.

### 10. Write it down

One picture, the three to five decisions with reason and price, what was not chosen.

## Done when

- Somebody new understands the picture in five minutes
- Each box has a reason that a user would notice
- The bad days were walked through with the people who run it
- The thin path runs

## Common mistakes

- Products first, needs afterwards.
- Services for a team of five.
- "So that we are flexible." For what?
- Copying what a company with 5,000 developers does.
- No plan for deleting, moving, bringing back data.

## Files

| Open | When |
|---|---|
| [references/shapes.md](references/shapes.md) | One program, modules, services, events: when which |
| [references/bad-days.md](references/bad-days.md) | Going through failures |
| [references/failures.md](references/failures.md) | Designs that hurt, and the way out |
| [references/example.md](references/example.md) | Booking for 30 sports halls |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

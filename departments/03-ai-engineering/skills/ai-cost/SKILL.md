---
name: ai-cost
description: "Lowers what an AI feature costs without losing quality: measures by feature, finds the largest part, sends less, reuses the unchanged beginning, limits output and loops, uses batch and smaller settings, and sets limits that stop. Use when the bill rises or surprises, before a launch, when agents burn tokens, caching does not work, or you need the price per user or per result."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AI cost

Most of the money goes for text that the model has already read ten times. In a conversation or an agent, the **complete** history is sent again with each step: step 30 pays for everything of the 29 before. Whoever only looks at the price of the model misses that. So: first measure where it goes, then do the things that cost no quality, and only then those that do.

## When to use

- The bill surprises, or grows faster than use
- Before a launch: what does a user cost?
- An agent runs in circles
- Caching is on, and nothing becomes cheaper

Costs of a cloud: `cloud-cost`. Which model: `model-choice`. Window full: `context-budget`. Limits for several teams: `ai-gateway`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Measuring, calculating, trying on cases | Changing a live feature, other model |
| | Hard limits that could hit customers |

After **each** change run `evals`. Saving that nobody measures is mostly worse quality.

## Steps

### 1. Write along

With each call: feature, user (as a number), model, input, **from cache**, output, thinking, why it stopped, time, which step. Most answers contain these numbers.

### 2. Where does it go?

By feature, then by part: fixed beginning, history, documents, tool results, output. The largest one is the only one that counts now. [Measuring](references/measure.md).

### 3. Price for a result

All calls, also failed ones, divided by results that somebody could use.

### 4. Without loss

In this order:

1. Errors: loops, double calls, repeats without end
2. **Reuse** the unchanged beginning: [cache](references/cache.md)
3. Send less: unused tools, old results, three versions of a text
4. Write less: data instead of prose
5. Nobody waits? Batch

### 5. With a price

Less effort -> smaller model for a part -> fewer pieces or steps. One at a time, measured.

### 6. Same question again?

Store answers, if they are the same for **everybody**. Never across different rights.

### 7. Limits that stop

For each run (steps, tokens), user, day, feature. Plus an alarm at 50 and 80%. **Try it**: does it stop?

### 8. Calculate the launch

Users x uses x price, normal and for the 1% who use it most. What if it is ten times as much?

### 9. Look each week

Price for each result as a curve. A jump after a release: look at once.

## Done when

- A table shows feature, part, price for a result, before and after
- Quality was measured after each change, and is above the limit
- A limit was reached on purpose, and has stopped
- The bill of the provider fits to the own numbers, within some percent

## Common mistakes

- Smaller model first, and the time stamp at the top of the prompt destroys the cache.
- Tokens saved, and then three attempts instead of one.
- One key for everything: nobody knows who it is.
- Alarm by mail on Saturday, no limit.
- Price for input compared, while output and thinking are most of it.

## Files

| Open | When |
|---|---|
| [references/measure.md](references/measure.md) | Where does the money go? |
| [references/cache.md](references/cache.md) | Reusing the beginning, and why it does not work |
| [references/failures.md](references/failures.md) | Bill explodes, savings go wrong |
| [references/example.md](references/example.md) | An agent for 9,300 a month |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

---
name: observability
description: "Makes a program answer two questions from outside: are the users fine, and if not, why? Adds a few user-centered numbers, structured logs, one id through all parts, traces, and alerts that only wake people for something they must do, then proves it by causing a failure. Use before something goes live, when users notice problems first, when nobody knows why it happened, or when too many alerts are ignored."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Observability

You do not add logs in order to have logs. You add them so that somebody who is tired finds the answer at three o'clock at night. So begin with the **questions**: "Can people buy?" "Since when not?" "Who is affected?" "Which part?" Everything that answers none of these questions costs money and hides the rest.

## When to use

- Before the first real user
- "A customer wrote to us that..." is your alarm system
- After an incident: "we don't know why"
- 60 alerts each day, and nobody reads them

Running the collecting systems: `monitoring-stack`. Goals with an error budget: `slo-design`. Requests through many services: `distributed-tracing`. Traces of agents: `agent-tracing`. Logs for security: `security-logging`.

## Safety first

Logs are read by many people, and are stored for a long time. **Never** in logs: passwords, keys, sign-in tokens, card numbers, complete requests, health, private texts. Personal data only if needed, and then as an internal number. Check this with a test. Who may read, how long is it stored, who pays? These are decisions of the owner.

## Steps

### 1. What do users want to do?

Three to five things: sign in, search, pay. For each: how many try it, how many succeed, how long does it take? These are the most important numbers of all. Also for jobs: when was the last **successful** run?

### 2. Four numbers for each service

| Number | Question |
|---|---|
| Amount | How many requests? |
| Errors | How many fail? |
| Time | How long, p50 and p95? |
| Fullness | How close to the limit: memory, connections, queue, disk? |

### 3. Logs as data

One line for each thing that happened, with fields and not with sentences. Which fields and levels: [logs](references/logs.md).

### 4. One id through everything

Created at the entrance, passed on in each call, job and message, in each line. Use the standard `traceparent`. Show it to the user with an error, so that support can look for it.

### 5. A page that tells something

At the top: are the users fine? Below: the services. Below that: the machines. With releases as lines in the picture. At most ten pictures on the first page.

### 6. Few alerts

Ring only if a person has to do something **now**. Everything else becomes a task or a picture. Each alert has a first step. See [alerts](references/alerts.md).

### 7. Cause a failure

In the test system: stop the database, make an outside service slow, let a job fail. Count the time: until the alert, and until the cause. Only then is it finished.

### 8. Look after it

Each month: alerts without an action are deleted, missing ones added. After each incident: which line would have shown it at once?

## Done when

- You notice a failure of the main thing before the first customer writes
- From the alert to the responsible part: under ten minutes, tried in a real exercise
- A test makes sure that keys and passwords do not appear in logs
- Each alert has an owner and a first step

## Common mistakes

- Processor and memory are watched, and "can people pay?" is not.
- Alert for each error. After a week, the channel is muted.
- "Error: something went wrong".
- Everything is stored forever, and the bill is larger than that for the servers.
- A job that does not run makes no error. Nobody notices it.
- Identifier of the user as a label of a number: millions of curves, and the system stands still.

## Files

| Open | When |
|---|---|
| [references/logs.md](references/logs.md) | Fields, levels, code, what never goes in |
| [references/alerts.md](references/alerts.md) | What rings, thresholds, first step |
| [references/failures.md](references/failures.md) | Flood, cost, blind spots, key in the log |
| [references/example.md](references/example.md) | A job that had been silent for nine days |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

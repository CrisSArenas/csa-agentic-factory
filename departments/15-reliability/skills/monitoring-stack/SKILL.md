---
name: monitoring-stack
description: "Builds monitoring that finds faults before users do and costs less than the system itself: metrics, logs, dashboards, alerts, retention and labels with Prometheus, Grafana, OpenTelemetry, Loki, Datadog, CloudWatch or others. Use when setting up or cleaning up monitoring, for dashboards nobody reads, exploding label cardinality, expensive logs, missing metrics, PromQL questions, or choosing a monitoring tool."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Monitoring stack

Monitoring answers three questions, and each one wants another tool: **Is something wrong?** (numbers and alarms), **where?** (numbers by part, traces), **why?** (logs, profiles). Who mixes them, writes 40 TB of logs to find out that the shop is down.

## When to use

- New, or grown wild
- Alarms come too late, too often, or from the customer
- The bill for monitoring is frightening
- A dashboard, a PromQL question, a missing number
- For goals and alarm limits: `slo-design`. For one request through many services: `distributed-tracing`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, queries, dashboards in a test folder | New alarms that wake people, switching alarms off |
| | Agents on production machines, retention, deleting data |

Logs and labels must not contain: passwords, tokens, complete card numbers, names, mail addresses, free text of customers.

## Steps

### 1. From the user backwards

Which three ways matter? Which number says that they work? Begin with this, and not with "what can we measure?"

### 2. Four numbers for each service

| | |
|---|---|
| Traffic | Requests each second |
| Errors | Share |
| Time | p50, p95, p99. As a histogram, and never as an average |
| How full | The thing that gets full first: connections, memory, queue, disk |

And for each **resource**: how busy, how long is the line, how many errors.

### 3. Business numbers beside them

Orders in this minute against the same minute last week. Nothing finds more faults, and nobody in technology has thought of it.

### 4. Measure in one language

OpenTelemetry in the program, one collector between, and behind it any system. Then changing the system does not mean touching 40 programs. Use the common names (`http.server.request.duration`, `service.name`, `deployment.environment.name`).

### 5. Few values for a label

Each combination is a line of its own in the memory. `method` x `status` x `route`: good. User, order number, complete address: **never**. Calculate before:

```
series = copies x routes x codes x limits of the histogram
20 x 40 x 6 x 15 = 72,000     for one metric
```

### 6. Logs: fewer, and readable by machines

JSON, one line for an event, with time, level, service, trace number. Levels mean something: `ERROR` = somebody should look. In normal running: a line for each important thing that happened, and not for each step. See [decisions](references/decisions.md) for what to keep how long.

### 7. Dashboards in three layers

1. One page: are the users fine? For everybody, on the wall
2. One for each service: the four numbers, releases as lines, things it needs
3. Details, for the search

Each page answers **one** question, and it stands at the top. What nobody opened for 90 days goes away.

### 8. Alarms

Few, about users, with a first step. `slo-design`, alerts. Plus: disk full in X days, certificate, backup too old, **no data**.

### 9. Who watches the watcher?

An alarm that **always** rings (dead man's switch) goes to an outer service. If it falls silent, that one calls. And the monitoring does not live in the same cluster that it watches, or at least the alarm does not.

### 10. As code

Rules, dashboards, collector: in git, with a check in the pipeline (`promtool check rules`, `promtool test rules`).

### 11. Prove it

Break something on purpose in the test system: program off, slow database, full disk, monitoring itself off. Did the right person get the right message within five minutes? With the first step?

## Done when

- The four trials rang, and nothing else did
- A new person finds the ill service in two minutes, from page one
- Number of series and log volume have a limit and an owner
- The cost is known, and below an agreed share (often 10 to 15% of the system)

## Common mistakes

- Averages.
- 300 ready-made alarms, switched on, on the first day.
- Collecting everything "because we might need it".
- A wall of 60 small pictures.
- The same thing in three tools.
- An alarm that goes to a chat room with 400 messages a day.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Tools, what to keep, push or pull, cost |
| [references/promql.md](references/promql.md) | The queries that one needs, with traps |
| [references/failures.md](references/failures.md) | No data, too much, wrong numbers |
| [references/example.md](references/example.md) | 11,400 a month became 3,100 |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

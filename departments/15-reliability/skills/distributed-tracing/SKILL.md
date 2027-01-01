---
name: distributed-tracing
description: "Adds and uses tracing with OpenTelemetry to see where one request loses its time or fails across services, queues and databases: instrumentation, context, attributes, sampling, collector and reading traces. Use when a request goes through several services, for slow requests nobody can explain, broken or incomplete traces, missing spans after a queue, sampling questions, trace cost, or linking logs and traces."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Distributed tracing

A trace is the story of **one** request: who called whom, when, and how long it took. It answers the question that five teams cannot answer in a meeting: "Where are the three seconds?" It is worth the work when a request meets more than two programs, and it is useless if the thread breaks in the middle.

## When to use

- One request, several services, and nobody knows where it is slow
- Traces are broken, empty or too expensive
- After a queue, the story ends
- Logs and traces should find each other
- For numbers and alarms: `monitoring-stack`. One program only: a profiler is better, see `performance`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Building it in, trying it locally | Agents in production, full sampling in production |
| Reading traces | Writing contents of requests into spans |

In spans never: tokens, passwords, card numbers, complete SQL with values, mail addresses, texts of customers. Traces are read by many people.

## Steps

### 1. Choose one way of the user

The slowest or the most important. Not "all 40 services". One complete way is worth more than 40 halves.

### 2. First automatic

OpenTelemetry has ready-made parts for HTTP, databases and queues in all larger languages. Mostly some lines, or an agent. Four settings:

```
OTEL_SERVICE_NAME=checkout
OTEL_RESOURCE_ATTRIBUTES=deployment.environment.name=prod,service.version=1.8.3
OTEL_EXPORTER_OTLP_ENDPOINT=http://otel-collector:4318
OTEL_TRACES_SAMPLER=parentbased_always_on
```

### 3. The thread must not break

It travels in the header `traceparent`. Look at each crossing: proxy, gateway, queue, job, thread, browser. One trial request, and then count: are **all** services in it?

### 4. Queues

The sender writes the context into the message. The receiver begins its own trace with a **link** to it, or continues the same one. One message: continue. A group of 100 messages: links.

### 5. Some spans by hand

Only for steps that have a meaning: `calculate price`, `reserve stock`. Not for each function. Names **without** numbers: `GET /orders/{id}`, and the number as an attribute.

### 6. Attributes for which you will search

Customer **number** (not name), kind of payment, size of the cart, feature flag, version. Five good ones. They are what a metric must not have.

### 7. Choose which ones to keep

See [decisions](references/decisions.md). Recommended for the start: everything through the collector, and there: **all** with errors, **all** slow ones, and 5% of the rest.

### 8. Logs find traces

Write `trace_id` and `span_id` into each log line. Most libraries do it by themselves. And metrics show an example trace (exemplar).

### 9. Read

Open a slow one, and ask in this order:

1. Which line is the longest **without** anything below it? There the time is.
2. A staircase? One after the other, and it could be at the same time
3. Many equal small ones? A question for each row (N+1)
4. An empty space between two spans? Waiting: pool, lock, garbage collection, or something without tracing
5. Compare with a **quick** one of the same kind. The difference is the answer

### 10. Prove it

The example request from step 1: complete, in one picture, findable by order number. And the cost for a month is calculated.

## Done when

- A trial request shows all services, also after the queue
- A person who does not know the system finds the slowest step in two minutes
- From an error in the log, one click leads to the trace
- No secrets in attributes: 50 spans read by hand

## Common mistakes

- Spans for each function. 4,000 in one request.
- Numbers in names. Then nothing can be grouped.
- Each service decides for itself what to keep. Then each trace is a torso.
- Tracing as a replacement for metrics. With 5%, one cannot count.
- Everything is built in, and nobody was ever shown how to read it.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Sampling, collector, tools, cost, languages |
| [references/failures.md](references/failures.md) | Broken, empty, wrong traces |
| [references/example.md](references/example.md) | Where the 3.4 seconds were |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

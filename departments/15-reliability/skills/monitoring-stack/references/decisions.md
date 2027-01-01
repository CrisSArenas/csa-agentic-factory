# Monitoring decisions

## Which system?

| | Good if | Know |
|---|---|---|
| Prometheus, Grafana, Loki, Tempo, by yourself | Somebody knows it, Kubernetes is there, much data | Work: updates, storage, high availability |
| The same as a service (Grafana Cloud, managed Prometheus of the clouds) | You want the standard, without the work | Price by series and GB |
| Datadog, New Relic, Dynatrace | Everything in one, quick start, money is there | Price by host, by own metric, by GB. Surprises are normal. Set limits on the first day |
| CloudWatch, Azure Monitor, Google Cloud Monitoring | Only this cloud, small | Good enough for a long time |
| Sentry or similar | Errors in the program, with the line of code | In addition to one above |

For five services: the one of your cloud, plus errors in Sentry. Really.

Whatever it is: measure with OpenTelemetry, and the door stays open. Signals for traces, metrics and logs are stable in the larger languages. Look at the status page for yours.

## What do I keep, and how long?

| | Fine | Coarse |
|---|---|---|
| Metrics | 15 to 30 days | 13 months, for comparing with last year |
| Logs of programs | 7 to 14 days quick to search | 30 to 90 cheap |
| Logs for safety and audit | By law and `security-logging` | Apart, cannot be changed |
| Traces | 7 days, a selection | |

Each log that is kept needs an answer to: who looks at it, when?

## Number, log or trace?

| Question | Take |
|---|---|
| How many, how quick, since when? | Metric. Cheap, independent of traffic |
| What exactly happened to order 4711? | Log |
| Where does this request lose time? | Trace |
| Which line of code burns the processor? | Profile |

A log line that is only counted should be a metric. A metric with an order number should be a log.

## Pull or push?

Prometheus fetches by itself. Good: it notices that something does not answer (`up == 0`). For short jobs: let them write their result somewhere, or push over OTLP. Behind foreign walls: an agent there that pushes.

## Names

```
http_server_request_duration_seconds      what, with the unit in the base size
orders_total{result="declined"}           a counter ends with _total
queue_oldest_message_age_seconds          age, and not only the number
```

Seconds and bytes, and never milliseconds and megabytes. `team` and `service` as a label everywhere. This is decided once, for all.

## Limits of a histogram

Choose them around the goal: if it is 800 ms, there must be a limit at 0.8. Or take native histograms (stable in Prometheus since 3.8): no limits to choose, fewer series, more exact.

## What does it cost?

Rough values for a start: 10 to 15% of what the system costs. Three levers, in this order:

1. Do not make it: debug off, health checks not logged
2. Throw it away in the collector: labels, whole metrics that nobody asks
3. Store it cheaply, and shorter

The most useful question of the year: **which metrics are used in no dashboard and in no alarm?** Mostly it is more than half. `mimirtool analyze`, or the report of your provider.

## Checked

Checked on 2027-01-01: [state of OpenTelemetry](https://opentelemetry.io/status/), [names for HTTP](https://opentelemetry.io/docs/specs/semconv/http/http-metrics/), [names in Prometheus](https://prometheus.io/docs/practices/naming/), [native histograms](https://prometheus.io/docs/specs/native_histograms/), [the four numbers](https://sre.google/sre-book/monitoring-distributed-systems/), [good dashboards](https://grafana.com/docs/grafana/latest/dashboards/build-dashboards/best-practices/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

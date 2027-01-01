# Tracing decisions

## Do I need it?

| Situation | |
|---|---|
| One program, one database | No. Logs with a number for the request, and the slow query log |
| Two to four services | Useful. Automatic parts only |
| More, queues, several teams | Yes |
| AI applications with several steps and tools | Yes. Each call of a model and tool is a span, with tokens and price |

## Which ones do I keep?

| Way | Good | Bad |
|---|---|---|
| All | Simple, complete | Price. Fine up to some hundred requests a second |
| At the beginning (head): 5% by chance | Simple, cheap | The one interesting trace is mostly not in it |
| **At the end (tail)**, in the collector | Keeps errors and slow ones, throws away the boring ones | The collector needs memory, and all parts of a trace must come to the **same** one |

An example for the collector:

```yaml
processors:
  tail_sampling:
    decision_wait: 10s
    num_traces: 100000
    policies:
      - { name: errors, type: status_code, status_code: { status_codes: [ERROR] } }
      - { name: slow, type: latency, latency: { threshold_ms: 1500 } }
      - { name: rest, type: probabilistic, probabilistic: { sampling_percentage: 5 } }
```

Several collectors: two layers. The first one distributes by trace number (`loadbalancing` exporter), the second decides.

Whoever keeps only some must not calculate numbers from it. Make metrics **before** the choice (`spanmetrics` connector).

`parentbased`: who comes later follows the decision of the first one. Otherwise, traces are torn.

## Collector: yes or no?

Yes, from the second service on. It takes: repeating, hiding secrets, choosing, changing the target without touching a program. One beside each node as an agent, or one central. Start with one central, two copies.

## Where do I put it?

| | |
|---|---|
| Jaeger | Open, simple, for the start |
| Grafana Tempo | Cheap storage in object storage, together with Grafana |
| Cloud provider | Little work |
| Datadog, Honeycomb, New Relic and others | Strong in searching and comparing |

Important for choosing: can I search by **any** attribute? "All slow requests, grouped by version". This is the question with which one finds things.

## What does it cost?

```
spans a day = requests x spans for each request x kept share
```

5 million x 60 x 8% = 24 million spans a day, at about 500 bytes = 12 GB. Multiply by your price for GB or events.

The program itself: mostly 1 to 3% processor. Measure. Too much? Fewer spans by hand, export in groups (`BatchSpanProcessor`, the default).

## Names and attributes

The common names of OpenTelemetry for HTTP, databases, queues. And your own with a prefix: `shop.cart.items`, `shop.customer.id`. A short list in git. Otherwise, there is `customerId`, `customer_id` and `cust`.

## Browser and app

Begin the trace in the browser, and you see the network and the page too. Costs: size of the script, the address of the collector must be reachable from outside (own small entrance with limits), consent according to your rules. Second step, and not the first.

## Checked

Checked on 2027-01-01: [state of OpenTelemetry for each language](https://opentelemetry.io/status/), [choosing traces](https://opentelemetry.io/docs/concepts/sampling/), [names](https://opentelemetry.io/docs/specs/semconv/http/http-metrics/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

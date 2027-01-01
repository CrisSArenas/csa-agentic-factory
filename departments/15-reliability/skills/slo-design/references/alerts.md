# Alarms by speed

## The idea

**Burn rate** is the speed at which the budget is used. 1 means: exactly empty at the end of the month. 14.4 means: in two days.

```
burn rate = error rate now / allowed error rate
99.9%, now 1.44% errors:  0.0144 / 0.001 = 14.4
```

## Which speeds?

For 30 days:

| Uses | In | Burn rate | Look also at | Does |
|---|---|---|---|---|
| 2% of the budget | 1 hour | 14.4 | 5 minutes | Wakes somebody |
| 5% | 6 hours | 6 | 30 minutes | Wakes somebody |
| 10% | 3 days | 1 | 6 hours | Ticket for the morning |

These values come from the public SRE workbook of Google, and are a good start.

Why two windows? The long one says: it is serious. The short one says: it is **still going on**. Without the short one, the alarm rings for an hour after the repair.

Calculating it for another month: `rate = share x days x 24 / hours`. For 2% in 1 hour and 28 days: 0.02 x 672 = 13.4. The script does it.

## Prometheus

First record the error rate for each window, so that alarms stay quick and readable.

```yaml
groups:
  - name: slo-checkout
    rules:
      - record: job:slo_errors:ratio_rate5m
        expr: |
          1 - sum(rate(http_server_request_duration_seconds_bucket{job="checkout",http_response_status_code!~"5..",le="1.0"}[5m]))
            / sum(rate(http_server_request_duration_seconds_count{job="checkout"}[5m]))
      # the same for 30m, 1h, 6h, 3d
      - alert: CheckoutBudgetFast
        expr: |
          job:slo_errors:ratio_rate1h{job="checkout"} > 14.4 * 0.001
          and job:slo_errors:ratio_rate5m{job="checkout"} > 14.4 * 0.001
        labels: { severity: page, team: shop }
        annotations:
          summary: "Checkout: at this speed the budget of the month is gone in 2 days"
          runbook: https://wiki.corp.example/runbooks/checkout
```

The recording rule needs the label `job` in the result: write `sum by (job)` on both sides.

"Good" here means: not 5xx **and** under one second. Both in one number.

Look out: `le="1.0"` must exist as a limit of the histogram. Without it, the result is empty, and an empty result never rings. So always a second alarm: `absent(...)`.

## Quiet services

Add `and sum(rate(..._count[1h])) * 3600 > 100`: only with more than 100 requests in the hour. And an artificial request each minute for the rest.

## Every alarm that wakes

| Must | |
|---|---|
| Be about users, or soon | "Disk full in 4 hours" is allowed. "Processor at 90%" is not |
| Demand something **now** | If it can wait until 9:00, it is a ticket |
| Say what it is, how bad, and the first step | Link to the runbook |
| Be tried | Artificial fault, once a quarter |

## Cleaning up old alarms

List of the last 90 days: how often, and what was done? "Nothing" three times in a row: delete it, or make a ticket of it. Two weeks of the new ones in parallel, silent. Did they catch all real faults? Then the old ones away.

## Checked

Checked on 2027-01-01: [alarms on SLOs](https://sre.google/workbook/alerting-on-slos/), [alarms in Prometheus](https://prometheus.io/docs/practices/alerting/), [names of HTTP metrics](https://opentelemetry.io/docs/specs/semconv/http/http-metrics/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

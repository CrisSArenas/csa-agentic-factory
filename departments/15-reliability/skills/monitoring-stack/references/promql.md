# The PromQL that one needs

`[5m]` must be at least four times the distance between two measurements.

## The four numbers

```promql
# requests each second, by route
sum by (http_route) (rate(http_server_request_duration_seconds_count{job="shop"}[5m]))

# share of errors
sum(rate(http_server_request_duration_seconds_count{job="shop",http_response_status_code=~"5.."}[5m]))
  / sum(rate(http_server_request_duration_seconds_count{job="shop"}[5m]))

# p95. First add, then calculate. Never the average of p95
histogram_quantile(0.95, sum by (le, http_route) (rate(http_server_request_duration_seconds_bucket{job="shop"}[5m])))

# how full: connections
sum(db_client_connection_count{state="used"}) / sum(db_client_connection_max)
```

## Compare with last week

```promql
sum(rate(orders_total[15m])) / sum(rate(orders_total[15m] offset 1w)) < 0.5
```

Good alarm for shops. Exception for holidays: needs also more than N orders last week.

## Full in four days?

```promql
predict_linear(node_filesystem_avail_bytes{fstype!~"tmpfs|overlay"}[6h], 4 * 86400) < 0
  and node_filesystem_avail_bytes / node_filesystem_size_bytes < 0.4
```

The second line prevents alarms from a short copy on an empty disk.

## Something is missing

```promql
up{job="shop"} == 0                                   # known, and does not answer
absent(up{job="shop"})                                # nobody even looks for it anymore
time() - job_last_success_timestamp_seconds > 26*3600 # the nightly job has not run
```

A query without a result **never** rings. That is the most frequent reason for silence.

## Who is different from the others?

```promql
topk(3, sum by (pod) (rate(container_cpu_usage_seconds_total{namespace="shop"}[5m])))
max by (pod)(p95) > 2 * scalar(quantile(0.5, p95))    # p95 as a recorded rule for each pod
```

## Traps

| Wrong | Because | Right |
|---|---|---|
| `rate(sum(x))` | Restarts of single counters become wrong peaks | `sum(rate(x))` |
| `avg(p95)` | Percentiles cannot be averaged | Add the buckets |
| `rate(gauge)` | `rate` is for counters | `deriv`, `delta` |
| `increase(...[1h])` is 3.97, and not 4 | It is extrapolated | Round, do not wonder |
| `a / b` is empty | Labels are different | `on(...)`, `ignoring(...)`, or the same `sum by` on both sides |
| `a / b` gives several lines | One side has more of a label | `group_left` |
| An alarm flickers | The short window | `for: 5m`, `keep_firing_for: 10m` |
| `status=~"5"` | Patterns must fit completely | `"5.."` |

## Look for the heavy ones

```promql
topk(10, count by (__name__) ({__name__=~".+"}))       # expensive. Not every minute
```

Or the page `/tsdb-status` in Prometheus: metrics and labels with the most values.

## Test a rule

```yaml
# promtool test rules checkout_test.yml
tests:
  - interval: 1m
    input_series:
      - series: 'up{job="shop"}'
        values: '1x10 0x10'
    alert_rule_test:
      - eval_time: 16m
        alertname: ShopDown
        exp_alerts: [{ exp_labels: { job: shop, severity: page } }]
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Monitoring failures

## A. No data

Go along the way: program -> agent or collector -> storage -> query.

1. Does the program show it? `curl -s localhost:9464/metrics | grep NAME`
2. Does somebody fetch it? Prometheus: "Targets", with the error beside it
3. Does the collector throw it away? Its own numbers: `otelcol_exporter_send_failed_*`, `otelcol_processor_dropped_*`, and queue
4. Is it there under another name? OpenTelemetry changes points into underscores, and adds the unit
5. Wrong time? The clock of the machine
6. Wrong tenant, wrong cluster in the query?

## B. Too many series

Signs: Prometheus eats memory, dies, and needs 20 minutes to start. Or the bill.

| Cause | Repair |
|---|---|
| Address with a number inside: `/orders/48213` | The pattern: `/orders/{id}` |
| User, session, mail as a label | Out. Into the log |
| Error text as a label | A fixed short list |
| Name of the pod in each metric, with 50 releases a day | Shorter keeping, or add it up in the collector |

At once: throw the label away in the collector or with `metric_relabel_configs`. Then repair the program. And a limit for each target (`sample_limit`), so that one team cannot take down everything.

## C. The number is wrong

- p99 is always 10 seconds: the last limit of the histogram is 10.
- Errors are 0, and users complain: see `slo-design`, failures, A.
- Processor at 12%, and everything is slow: 12% of 64 cores is one core at its end, and the program can use only one.
- Everything twice: two Prometheus servers, and the query adds both. Remove the double (`replica` label).
- Gaps at each release: too short window.

## D. Logs

| Sign | Cause |
|---|---|
| Lines are missing | The agent has a limit, or the container was faster than the turning of files |
| One error is 40 lines | Not JSON. Each line of the stack is an own event |
| Times jump | Each service has another time zone. UTC everywhere |
| Nobody finds the lines that belong together | No trace number |
| Names of customers inside | Filter in the program, and not first in the storage. And look who has already read it |
| Cost has doubled on Tuesday | Debug. Which service, which pattern? Top ten by volume |

## E. Alarms

| Sign | Cause |
|---|---|
| Did not ring | Result was empty. Or silenced "for the release" in March. Or the way to the phone is broken |
| 200 at once | One cause, many signs. Group by cluster and service. If the network is gone, silence what is behind (`inhibit_rules`) |
| Rings, and is good after a minute | Wrong limit, or too short |
| Goes to somebody who left the company | Owner is a group. Check the list each month |

## F. Dashboards

Nobody can tell if something is wrong: no line for "normal", no comparison with last week, axis does not begin at 0, 14 colors. Ask somebody from another team: "What do you see?" If it takes more than 10 seconds, it is not good.

## G. It was down together with the system

The same cluster, the same login, the same DNS, the same cloud account. The most important alarm must come from **outside**: one test each minute from another provider. That costs a few euros.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

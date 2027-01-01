# Tracing failures: sign, cause, proof, repair

## A. Nothing arrives

1. `OTEL_TRACES_EXPORTER=console`: does the program make spans at all?
2. Address and way: 4317 is gRPC, 4318 is HTTP. Mixed up is the most frequent cause.
3. Collector: exporter `debug`, `verbosity: normal`. Does it arrive? Its own numbers: `otelcol_receiver_accepted_spans`, `..._refused_spans`, `otelcol_exporter_send_failed_spans`.
4. Program is short (job, function): it ends before the group is sent. `forceFlush` or `shutdown` at the end.
5. The choice: 0%? `OTEL_SDK_DISABLED=true`?
6. The library was loaded **before** tracing began. In Node and Python, tracing must start first.

## B. The trace is torn

| Where | Cause | Repair |
|---|---|---|
| At a proxy or gateway | It throws away or renews `traceparent` | Pass it on. Look with `curl -v` at the last service |
| Between two languages | One uses an old format (B3) | `OTEL_PROPAGATORS=tracecontext,baggage,b3` for the time of the change |
| After a queue | Nobody writes the context into the message | Header of the message. SQS: `MessageAttributes`, at most 10 |
| In the same program | Thread, pool, callback loses the context | Ready-made part for this library, or pass it on by hand |
| Only sometimes | Each service chooses for itself | `parentbased` everywhere |
| From outside comes a strange trace number | A customer sends his own | At the border: begin a new one, and keep the old one as a link |

"Missing parent" in the picture: this part was thrown away or has not arrived yet.

## C. It is there, and wrong

- Child begins **before** its parent: clocks of two machines. Some milliseconds are normal. More: repair the time.
- Service `unknown_service:node`: `OTEL_SERVICE_NAME` is missing.
- 90% of the time in one span "GET": nothing below it has tracing. Build it into the database driver.
- All green, and the customer had an error: exceptions are caught, and nobody sets the state. `span.recordException`, `setStatus(ERROR)`.
- 4xx is red at the server: by the rules, it is no error of the server.

## D. Too much

| Sign | Cause |
|---|---|
| 3,000 spans in one request | A question for each row. This is a **find**, and no fault of tracing |
| Bill | Health checks. Throw them away in the collector, or in the program |
| Collector dies | Memory for waiting. `memory_limiter` as the first processor, smaller `num_traces`, more copies |
| Program gets slower | Simple instead of group sending. Too many attributes |

## E. Secrets in spans

The automatic parts can write addresses with tokens, SQL with values, headers. Look at 50 real spans. Hide in the **program**, and as a second net in the collector:

```yaml
processors:
  attributes/clean:
    actions:
      - { key: http.request.header.authorization, action: delete }
      - { key: url.query, action: delete }
```

Found something? Then it was visible for everybody with access. Change the token. Delete the traces.

## F. The collector itself

- Two copies, and traces are torn since then: the parts of one trace go to different ones. A first layer that distributes by trace number.
- After an update, a setting has another name. Check the file with `otelcol validate --config=FILE` in the pipeline.
- The target is down for ten minutes: does the queue hold it? `sending_queue` with storage on the disk, if losing is not fine.

## G. Nobody uses it

The most frequent one. Once in two weeks, 20 minutes, the team opens the three slowest traces of the week together. After a month, everybody can do it, and three things were repaired.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

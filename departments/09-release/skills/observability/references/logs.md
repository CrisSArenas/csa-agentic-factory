# Logs that answer questions

## One line, one event

```json
{"time":"2027-01-12T10:22:31.412Z","level":"error","service":"checkout","version":"5.2.0","trace_id":"4bf92f3577b34da6a3ce929d0e0e4736","action":"pay","result":"provider_timeout","provider":"cards","order_id":"o_8812","ms":5003}
```

| Field | Why |
|---|---|
| `time` | UTC, with milliseconds |
| `level` | See below |
| `service`, `version` | Who? And since which release? |
| `trace_id` | Everything that belongs together |
| `action` | What was tried, from a fixed list |
| `result` | How it ended, from a fixed list |
| `ms` | How long |
| Identifiers | Order, job, internal number of the customer |

Same names in all services: `order_id` everywhere, and not `orderId`, `order` and `oid`. The names of OpenTelemetry ([semantic conventions](https://opentelemetry.io/docs/specs/semconv/)) are a good common base. *Checked on 2027-01-01.*

## Levels

| Level | Meaning | Example |
|---|---|---|
| error | Somebody did not get what they wanted, and it was our part | Payment cannot be done |
| warn | Worked, but not normally | Third try successful |
| info | Important step | Order created |
| debug | For searching, normally off | Calculated values |

A wrong password of a user is no `error`. Otherwise you will look for real errors among thousands.

## Weak and better

| Weak | Better |
|---|---|
| `Error!` | `action=pay result=provider_timeout ms=5003` |
| `User Anna Berg bought...` | `action=order_created customer_id=c_771` |
| `Starting... done.` | One line at the end with the result and the time |
| The same error on five levels | Once, where it is decided |

## Code

```python
import json, logging, sys, time

ALLOWED = {"service", "version", "trace_id", "action", "result", "ms", "order_id", "customer_id", "provider"}

class AsJson(logging.Formatter):
    converter = time.gmtime

    def format(self, record):
        line = {"time": self.formatTime(record, "%Y-%m-%dT%H:%M:%S") + f".{int(record.msecs):03d}Z",
                "level": record.levelname.lower(), "message": record.getMessage()}
        extra = getattr(record, "data", {})
        line.update({k: v for k, v in extra.items() if k in ALLOWED})
        return json.dumps(line, ensure_ascii=False)

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(AsJson())
logging.basicConfig(level=logging.INFO, handlers=[handler])

logging.getLogger("checkout").info("paid", extra={"data": {"action": "pay", "result": "ok", "ms": 412}})
```

The list of allowed fields is the protection: what is not on it does not get in. A list of forbidden words always forgets one. The free text in `message` stays a gap. So write only fixed texts there, never values.

## Passing on the id

The header `traceparent` ([W3C Trace Context](https://www.w3.org/TR/trace-context/)) has the form `00-<trace-id>-<span-id>-<flags>`. Ready libraries such as [OpenTelemetry](https://opentelemetry.io/docs/) create it and pass it on. Do not forget: queues, timed jobs, calls to others.

## Amount

- Successful requests with much traffic: keep a share, for example 1 of 20
- Errors and slow ones: keep all
- Write into each line with which share it was kept, or the counts will be wrong

## How long

Short for searching (14 to 30 days), longer only for what the law or security requires. Ask the owner, and delete automatically.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

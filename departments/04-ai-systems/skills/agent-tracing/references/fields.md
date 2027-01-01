# Fields

Checked on 2027-01-01: names for AI exist in the [OpenTelemetry conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) (`gen_ai.*`). Parts of it are still marked as in development, so look at the state. Using the standard means: each tool for traces understands it.

## A run

```json
{"run": "r_19", "job": "late_parcel", "started": "2026-05-04T10:15:00Z", "ms": 14200,
 "versions": {"agent": "2.4.1", "prompt": "p31", "model": "...", "tools": "t12"},
 "by": "user_8841_hash", "from": "mail", "steps": 6, "tokens_in": 21400, "tokens_cached": 15100, "tokens_out": 910,
 "cost": 0.031, "ended": "finished", "success": true, "checked_by": "code"}
```

`ended`: `finished`, `limit_steps`, `limit_cost`, `limit_time`, `handed_over`, `stopped_by_person`, `error`.

`success` can come later: a person judges, the customer writes again. So allow it to be added afterwards.

## A step

```json
{"run": "r_19", "step": 4, "parent": 1, "kind": "tool", "name": "carrier_status",
 "ms": 320, "ok": true, "out_tokens": 210, "repeat_of": null, "refused": null}
```

| `kind` | In addition |
|---|---|
| `model` | Tokens (read, from cache, written, thinking), price, **why it stopped** |
| `tool` | Parameters (cleaned), size of the result, error, kind of error |
| `check` | What was checked, result |
| `approval` | Who, how long, yes or no |
| `helper` | Id of the run of the helper |

`repeat_of`: same tool, same parameters as step N. The best sign for circles.

## Passing the id on

To tools in the same program: as a parameter of the run. To services: header `traceparent`. To MCP servers: the same names in `_meta` (described in the specification since 2026-07-28). To helpers: id of the parent.

## Cleaning

Before writing, by **allowed** fields:

```python
ALLOWED = {"carrier_status": {"parcel_no"}, "find_order": {"order_no"}}

def clean(tool, params):
    return {k: (v if k in ALLOWED.get(tool, ()) else f"<{type(v).__name__}>") for k, v in params.items()}
```

New tool, not in the list: nothing is shown. That is the right way round.

For contents: names, mails, numbers replaced. Known forms of keys removed. Stored apart, encrypted, 7 to 30 days, access logged.

## How much?

Numbers: always, for all. Contents: all failures and expensive ones, 1 to 10% of the rest. Decide **after** the run, otherwise you throw away exactly the interesting ones.

## Write must not disturb

Besides the work, in bundles, with a limit. If the store for traces is down, the agent goes on. But: for actions that change something there is a second, firm record (audit). There: no record, no action.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

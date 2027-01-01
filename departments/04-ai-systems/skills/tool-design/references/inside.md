# Inside

```python
def refund_order_line(line_id: str, reason: str, *, user, run) -> str:
    line = db.line(line_id, owner=user.id)                    # right of the person, never of the program
    if line is None:
        raise ToolError(f"No line {line_id} in the orders of this customer. Lines: find_order(order_no).")
    if line.refunded_at:
        return f"Already refunded on {line.refunded_at:%d %B}: {line.amount}. Nothing was done."
    if reason not in REASONS:
        raise ToolError(f"reason must be one of: {', '.join(REASONS)}.")
    if limits.day_total(user.id) + line.amount_cents > 10_000:
        return ask_person(line, reason, run)                  # limit in code
    refund = payments.refund(line.payment_id, line.amount_cents,
                             idempotency_key=f"refund-{line.id}", timeout=10)
    audit(run, user, "refund", line.id, line.amount_cents, refund.id)
    return f"Refunded {line.amount} to the card. Number {refund.id}. Arrives in 3 to 5 working days."
```

What is in there:

| | Why |
|---|---|
| `user`, `run` come from the program | The model cannot name somebody else |
| `owner=user.id` in the query | No forgotten check afterwards |
| Foreign and missing: same answer | Does not tell what exists |
| Amount from the database | Cannot be negotiated |
| Already done = friendly, no error | Repeats do no harm |
| Limit across the day | 20 small ones are a large one |
| Key against doubles, time limit | Network |
| Log with run and person | Afterwards one can see who |

## Levels

| Level | Example | Rule |
|---|---|---|
| Read, own | My orders | Free, logged |
| Read, sensitive | Notes on health | Own tool, reason, seldom |
| Change, can be undone | Add a note, draft | Limits |
| Cannot be undone | Send, pay, delete | Person, or narrow limits |

Better: turn the third row into the second: trash instead of deleting, sending in 10 minutes with "Stop".

## Two steps for dangerous things

`prepare_refund` -> gives an overview and a number. `confirm_refund(number)` only works after a person has clicked. The click comes from the surface, and not from the model.

## Reading **and** sending

An agent that reads foreign text, sees private data, and can send something to outside, can be used to steal. Take away one of the three. `ai-threat-model`.

## Time

Longer than about 30 seconds: start, give back a number, `check_job(number)`. Otherwise it is called twice.

## Foreign errors

Do not pass on: stack, SQL, keys, paths. The model can show it to the user. Own sentence, number for the log.

## Code as a tool

"Run Python" is strong: one tool instead of 20, and large results stay outside of the window. Only in a closed box, without network or with a list, without secrets, with limits. `sandbox-setup`.

## Testing

As any function: right, wrong, foreign, twice, limit, other side away. Without a model, in milliseconds. And then with a model.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

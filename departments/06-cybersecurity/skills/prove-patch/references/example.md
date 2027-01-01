# Example: downloading invoices of others

*Made up. The arithmetic is real.*

## 1. Report

> "Signed in as a customer, I can open `/api/invoices/7001/pdf`, and it is not mine."

Repaired by a colleague in 20 minutes: in `InvoiceController.pdf`, check of the owner. "Fixed, can be closed."

## 2. Cause

"The number comes from the request, and the one who loads does not ask whose it is."

Not: "the check is missing in `pdf()`".

## 3. Four outputs

```
old version          FAILED  test_user_cannot_read... 200 != 404      passed  test_owner_can_still...
with the repair      passed  passed
repair taken out     FAILED  200 != 404
repair in again      passed  passed
```

## 4. Getting around it, 40 minutes

| | |
|---|---|
| `/api/v1/invoices/7001/pdf` | 404 |
| `/api/invoices/7001/PDF`, `.pdf` | 404 |
| `/api/invoices/07001/pdf` | 404 |
| `/api/invoices/7001/xml` | **200** |
| `/api/invoices?ids=7001,7002&format=zip` | **200** |
| `/api/orders/88/invoice` (order of Ana) | **200** |
| Blocked account | 401 |
| Link from the mail, token of Ben, number of Ana | 403 |
| GraphQL `invoice(id: 7001)` | 404 |
| Cache: Ana loads, then Ben the same address | **200**. Answer was stored for everybody for an hour |

4 of 10. The repair stood at one door of five.

## 5. At the right place

```python
def load_invoice(invoice_id, user):
    row = db.one("SELECT * FROM invoices WHERE id = %s AND customer_id = %s", invoice_id, user.customer_id)
    if row is None:
        raise NotFound()
    return row
```

The old function `get_invoice(id)` **deleted**. Then the compiler and a search show everybody who used it: 11 places. 3 of them jobs without a user: they get their own function, whose name says it: `load_invoice_for_system`.

Cache: `private, no-store` for everything with an account.

Ten attempts again, 6 new: 0.

## 6. Same elsewhere

`variant-hunt` with the sentence of the cause: offers and reminders, the same pattern. 2 more.

## 7. Was it used?

Log, 14 months: accounts that loaded more than 20 different invoices without being the owner. Two. One is the reporter (31). The other: 2,212 in one night in March.

So it is no repair any longer. It is an incident: 2,212 invoices, 1,870 customers. Told the one for data protection at 15:10. From then on, the time counts.

## 8. Release

Live 16:30. Commit: "Load invoices by customer". Customers written to after three days, text by the lawyer.

## 9. So that it is not possible again

Check in the pipeline: no query on tables with `customer_id` without it, exceptions in a list. Found in the first run: 4 more, all harmless jobs.

## What to notice

- "Fixed" after 20 minutes, and 4 of 10 attempts went through.
- Deleting the unsafe function found all places.
- Without step 10, nobody would have known of the night in March.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: an interface for partners, second try

*Made up. The arithmetic is real.*

## 1. First version, in use by 11 partners

```
GET /api/getData?type=3&cust=4411&all=1
-> 200 {"success": false, "msg": "Fehler 17"}
```

One address for everything, `type` from 1 to 14, documentation is a Word file. Support: 70 questions a month. Most frequent: "What is error 17?"

## 2. What do they really do?

Log of 30 days, by partner:

| | Share |
|---|---|
| Are there new orders? (`type=3&all=1`, **all** orders, each minute) | 91% |
| State of one order | 6% |
| Send a tracking number | 2.8% |
| 11 other types | 0.2% |

Three tasks. And the first one loads up to 40 MB each minute, to find two new orders.

## 3. Calls before code

```
GET  /v1/orders?updated_after=2026-05-04T08:00:00Z&limit=100
POST /v1/orders/ord_81/shipments   { "carrier": "dhl", "tracking_number": "00340..." }
Webhook  order.created  { "id": "evt_7", "order_id": "ord_81" }
```

Shown to two partners, as a page of paper. Nothing was built yet.

Partner A: "What if I send the number twice?" -> Key against doubles, and: same number for the same order = same answer.
Partner B: "`updated_after`: and if two have the same second?" -> Right. Mark (cursor) instead of a time: `after=c_9f`. Change on paper: two minutes.

## 4. Errors

```json
{ "error": { "code": "order_already_shipped",
  "message": "Order ord_81 already has a shipment from 4 May. Use POST /v1/orders/ord_81/shipments/additional for a second parcel.",
  "request_id": "r_82h" } }
```

The text says what to do.

## 5. A stranger tries it

Ines from accounting (can program a little), three tasks, only the page. 40 minutes. She stops twice:

1. "Where do I get a key?" Stood on page 2. Now at the top
2. She sent `tracking_number` as a **number**. Leading zeros gone. Error said "invalid". Now: "must be text, in quotes: \"00340...\""

## 6. With the key of another partner

Test for each call, by machine: partner B asks for `ord_81` of A. `GET`: 404, good. `POST .../shipments`: **200**. Forgotten there. Repaired, before anybody had used it.

And the old interface? Tried the same: `cust=4412`. Comes. For six years. So that was closed on the same day, log looked at: one partner had asked for foreign numbers 3 times, by a typing error. Reported to the person for data protection.

## 7. Moving 11 partners

| Month | |
|---|---|
| 0 | New one is there. Personal mail to each, with **their** three calls in the old and new form |
| 2 | 6 over |
| 4 | Old one off for two hours, announced. 2 call: "Something is broken!" They had read nothing |
| 6 | 11 over. Old one: 410 |

## 8. Compared

| | Before | After |
|---|---|---|
| Questions a month | 70 | 6 |
| Data out a day | 610 GB | 1.1 GB |
| New partner until the first order | 3 weeks | 2 days |
| Calls | 1, with 14 types | 5 |

11 types were never built again. One partner asked for one of them after three months. It is now the sixth call.

## What to notice

- The log said what the interface must do. The Word file had said what it can do.
- Two partners and a sheet of paper found the fault with the seconds.
- The test with a foreign key found a hole in the new one **and** in the old one.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Texts that models understand

## Before and after

| Before | After |
|---|---|
| `getData(id, type, flag)` "Gets data" | `carrier_status(parcel_no)` |
| | "Where a parcel is now, by the carrier's data. Use it when somebody asks where a parcel is or when it arrives. Not for returns: `return_status`. Gives state, last place, promised date (or 'none promised'), five newest events. Data can be up to 2 hours old." |

Parts: what. When. When not, and what instead. What comes back. What one must know (age, limits, effects).

Two to six sentences. Each costs tokens at **each** call, and a wrong choice costs more.

## Parameters

```json
{
  "type": "object",
  "properties": {
    "parcel_no": {"type": "string", "pattern": "^[A-Z]{2}[0-9]{9}$", "description": "From find_order, for example 'DE123456789'"},
    "since": {"type": "string", "format": "date", "description": "Only events from this day on. Leave out for the five newest"}
  },
  "required": ["parcel_no"],
  "additionalProperties": false
}
```

- Name says the unit: `amount_cents`, `max_minutes`
- Say where the value comes **from**: "from `find_order`"
- Example in the text, for strange forms
- Most frequent case without optional ones
- Strict mode of the provider: then the form is always right. The meaning is not

Accept what people write: `de 123456789` -> clean it, instead of refusing.

## Results

```
parcel DE123456789: on the way
last seen: Leipzig, 4 May 06:12 (hub)
promised: 5 May (carrier)
events (5 of 23): ...
parcels in this order: 2. The other one: DE123456790
```

- Most important first
- Words and numbers, no codes: "on the way", and not `ST_07`
- Ids with which it goes on
- **Say what is missing**: "5 of 23", "none promised". Otherwise it thinks that this is all
- Text or JSON? Both work. Short counts
- Large: into a file, give back place and a summary
- Foreign text in marks, with its origin: `<customer_note>...</customer_note>`

## Nothing found

`[]` is not enough. "No orders for ana@... in the last 90 days. Older ones: `since=2024-01-01`. Another address of this customer: none known."

## Done

"Draft D-118 stored, **not sent**. It is sent by a person." So that it does not tell the customer "has been sent".

## How many tools?

Until about 20, most models choose well, if they are clearly different. Above that: load by need (search for tools), or divide. And which ones were not used in the last 200 runs? Away.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Agreements with those who deliver

Most faults come from outside: somebody has changed something, and did not know that you exist. An agreement is not a legal paper. It is half a page, and lies beside the code of **both**.

```yaml
name: orders
owner: shop team, channel #shop-data
one row is: one order
key: order_id, never used twice
arrives: each day until 04:00, complete for the day before (time zone Europe/Madrid)
late changes: up to 30 days back
columns:
  order_id:     {type: string, empty: no}
  amount_cents: {type: integer, empty: no, rule: ">= 0", means: "with tax, without shipping"}
  currency:     {type: string, values: [EUR, CLP, USD]}
  coupon:       {type: string, empty: yes, means: "empty = none used"}
personal: customer_email
changes: new columns any time. Everything else: 30 days before, in the channel
```

The column "means" is the most valuable. Kinds are checked by machines. Meaning only stands here.

## How do you get it, if nobody has time?

1. Write it yourself, from what you **see** in the data
2. Show it: "Is this right?" People like to correct, and do not like to write
3. Show what hangs on it: "With this, purchasing decides about 2 million a month"
4. Offer something: a message if their export is strange. Often you notice it before them

## Checked on both sides

| Side | |
|---|---|
| They | In their pipeline: does the new version still fit? Fails **before** it goes out |
| You | At the entrance: does what came fit? If not: stop, yesterday stays, message to the channel named above |

## What is a break?

| Change | |
|---|---|
| New column | Fine |
| Column away, renamed, other kind | Break |
| New value in a list | Mostly a break for somebody |
| **Same name, other meaning** | The worst. No machine sees it. Therefore: new meaning, new name |
| Comes two hours later | Break, if somebody waits |

## When something must break

New one beside the old one, both filled, readers move, old one away. As in `schema-change` and `api-design`.

## Inside the house

Your own tables are also delivered to somebody. Who reads them? Ask the log of the warehouse. Then write the same half page for the five that are read most.

## Too much

A contract for 400 tables, and nobody keeps it. Only where two teams meet, and it hurts.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

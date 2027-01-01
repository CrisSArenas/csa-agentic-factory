# What about the past?

Customer moves in June from Spain to Chile. Revenue in May by country: Spain or Chile? Both can be right. Ask the people with the question.

## Three ways

| You need | Do | Example |
|---|---|---|
| Only today | Overwrite | Telephone number, typing error in the name |
| The value at the moment of an event | Store it **at the event** | Price, country of delivery, tax rate at the order line |
| All values over time | One row for each version | Customer segment, price list, seller of a region |

The second one is the simplest and the most forgotten. An invoice never changes because somebody moves.

## Versions

```sql
CREATE TABLE customer_versions (
  customer_id  BIGINT,
  country      TEXT,
  valid_from   TIMESTAMP NOT NULL,   -- from here on, inclusive
  valid_to     TIMESTAMP,            -- until here, exclusive. Empty = still valid
  PRIMARY KEY (customer_id, valid_from)
);

SELECT l.order_id, v.country
FROM order_lines l
JOIN customer_versions v
  ON v.customer_id = l.customer_id
 AND l.ordered_at >= v.valid_from
 AND (l.ordered_at < v.valid_to OR v.valid_to IS NULL);
```

**Half open** on purpose: `>=` and `<`. With `BETWEEN`, the moment of the change belongs to two versions, and the line appears twice.

Three checks, each day:

1. No overlap: `valid_to` <= the next `valid_from`
2. Exactly one without an end for each customer
3. The join gives exactly as many lines as before

## When is a new version made?

Only if a column changes that somebody asks about. Otherwise, each "last login" makes a new version, and 50,000 customers become 90 million rows.

## Two times

"Valid from" (in the world) and "known since" (in our system) can differ: the move on 1 June is entered on 20 June. Must a report of 10 June give the same number again later? Then store both. Needed for money and law, mostly not elsewhere.

## Where does it come from?

If the source only knows today, take a picture each day and compare. dbt snapshots, streams and change data capture do that. What was before the first picture is unknown. Write that down.

## Correct, or changed?

"Birthday was typed wrongly" is a correction: overwrite it, also in old versions. "Has moved" is a change: new version. The source mostly does not say which. Then decide by column.

## Deleted

A mark `deleted_at`, and not the row away: old orders need the name of the article. Exception: a person has the right to be deleted. Then the personal columns are emptied, and the row stays: `data-privacy`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: one address becomes several

*Made up. The arithmetic is real.*

## 1. The wish

"Customers shall be able to store several addresses." Table `customers`, 3.2 million rows, with `street`, `zip`, `city`. First draft by somebody: new table `addresses`, copy everything, delete the columns, release. "An hour on Sunday."

## 2. Who uses it?

| Reader | Found by |
|---|---|
| shop-api: 9 places | Search |
| invoice-job | Search |
| label printing | Log of the database, user `labels`. Other repository, in another language |
| warehouse copy | Asked |
| Yearly mail of the customer council | Asked in the channel: "We take that directly, each November" |

With the draft, no labels would have been printed on Monday: 2,300 parcels.

## 3. Phases

```sql
-- 1 Add (release 410)
CREATE TABLE addresses (
  address_id  BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  customer_id BIGINT NOT NULL REFERENCES customers,
  street TEXT, zip TEXT, city TEXT,
  is_main BOOLEAN NOT NULL DEFAULT false
);
CREATE UNIQUE INDEX one_main_address ON addresses (customer_id) WHERE is_main;
```

One main address each, guaranteed by the database. For the main one: old columns = this row.

**2 Write both** (release 411). Whoever changes the address writes `customers` and the main row, in one transaction.

**3 Fill.** Portions of 5,000 by `customer_id`. 640 portions, 0.4 s each, 0.6 s pause: 640 s = 11 minutes. Rows that already exist are left:

```sql
INSERT INTO addresses (customer_id, street, zip, city, is_main)
SELECT customer_id, street, zip, city, true FROM customers
WHERE customer_id > :last AND customer_id <= :last + 5000
ON CONFLICT (customer_id) WHERE is_main DO NOTHING;
```

**4 Compare**, each hour:

```sql
SELECT COUNT(*) FROM customers c JOIN addresses a ON a.customer_id = c.customer_id AND a.is_main
WHERE (c.street, c.zip, c.city) IS DISTINCT FROM (a.street, a.zip, a.city);
```

Day 1: 0. Day 2: **14**. All changed between 9 and 11. By whom? The admin page of support writes directly into `customers`. Release 412: it too. The 14 repaired. Then seven days 0.

**5 Read new.** shop-api behind a switch: 5%, 50%, 100%. Invoices: first printed both ways for 500 orders, compared as text: equal. Labels: the other team, two weeks later. Council: gets a view.

Only now: customers can store a second address. Before that, old readers would have seen only half.

**6 Old one no longer written** (release 420). Before that: a day on which only the log was watched: who still reads `customers.street`? Nobody. Except ... the user `labels`, once, at 6:00. An old machine in the second warehouse. Moved.

**7 Remove.** First renamed: `street_to_delete`. Two weeks of silence. Council had been tested in October, and not in November. Then deleted, `lock_timeout` 2 s, done in 8 ms.

## 4. Count

| | Draft | Real |
|---|---|---|
| Time for work | 1 day | 4 days |
| Time passed | One Sunday | 9 weeks |
| Downtime | 1 hour | 0 |
| Parcels without a label | 2,300 | 0 |
| First use by customers | Monday | After 5 weeks |

"9 weeks!" Mostly waiting. Nobody sat there for nine weeks.

## What to notice

- The log of the database found the reader that search did not find. Twice.
- Comparing each hour found a **writer** that nobody knew.
- New ability only after all readers had moved.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

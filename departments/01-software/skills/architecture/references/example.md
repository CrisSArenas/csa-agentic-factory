# Example: booking for 30 sports halls

*Made up. The arithmetic is real.*

## 1. The wish

A town wants a system: clubs book halls. An offer lies there: 7 services, Kafka, Kubernetes, 380,000.

## 2. Numbers

| | |
|---|---|
| Halls | 30 |
| Clubs | 210, about 900 people with a login |
| Bookings a year | 41,000 |
| Busiest minute | 1 August, 8:00: free times open. 400 people at the same moment |
| May be away | Half a day, except for 1 August |
| Who cares for it | One person, half of their time |

41,000 a year = 112 a day. And a peak of 400 in one minute, once a year.

## 3. What may never happen?

1. Two clubs at the same time in the same hall
2. Somebody sees telephone numbers of youth trainers without a right

## 4. Design

```
Browser -> one program (pages + rules) -> PostgreSQL
                     |-> table "to do": mails, lists for caretakers
Login: account of the town (exists)
```

Three boxes. One container, two copies. Backup by the provider, restored each quarter.

**Number 1** is solved by the database, and not by code:

```sql
ALTER TABLE bookings ADD CONSTRAINT one_club_at_a_time
  EXCLUDE USING gist (hall_id WITH =, during WITH &&) WHERE (state = 'valid');
```

Two at the same millisecond: one gets a clear message. No lock, no service, no Kafka.

## 5. Modules

`halls`, `bookings`, `clubs`, `invoices`. Invoices read bookings by a function, and not by SQL. Checked in the pipeline.

Why invoices apart? They change for another reason: price list of the council. And accounting wants to replace them in two years.

## 6. Bad days

| | | Fine? |
|---|---|---|
| Program gone | Nobody can book. Lists for caretakers were printed yesterday evening | Yes |
| 400 at 8:00 | Calculated: each booking 15 ms. 400 x 15 = 6 s, one after the other. In truth, side by side. **Tried** with 1,000: slowest 2.1 s | Yes |
| Everybody presses again | The same club, same hall, same time: refused, "you have it already" | Yes |
| Somebody deletes a hall | Bookings hang on it: refused. Only "closed from ..." | Yes |
| Mail server gone | Stays in the table, goes out later | Yes |
| Club wants its data deleted | Names out, bookings stay as numbers | Yes, written down |
| The one person is ill | **No.** Second person of the town's IT has practised the release | Now yes |

## 7. Not decided, with a sign

- App for the phone: if more than a third ask for it. The page works on the phone
- Other towns as customers: then `town_id` everywhere. **Put into the tables now**, because it is hard later. Costs: one column
- Opening doors by code: own small program at the hall

## 8. Compared

| | Offer | Built |
|---|---|---|
| Parts | 7 services, Kafka, Kubernetes | 1 program, 1 database |
| Price | 380,000 | 74,000 |
| Each year | 2 people, 41,000 for running | Half a person, 1,900 |
| Until the first club booked | 11 months (plan) | 7 weeks (thin path: one hall, one club, without invoices) |

1 August, 8:00: 437 people. Slowest 1.4 seconds. 61 got "already taken", and at once a list of three free ones nearby. Nobody had ordered that. It came from the walk through "two at the same time": what does the second one see?

## What to notice

- 112 a day. This number made six services disappear.
- The most important rule stands in one line of SQL.
- `town_id` was the one thing for later that was worth it, because it is dear to add.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

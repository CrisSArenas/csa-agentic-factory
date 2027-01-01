# Example: 30 connections, and everybody waits

*Made up. The arithmetic is real.*

## 1. The night of the release

Order service, Spring Boot, Java 21. Since the evening: `Connection is not available, request timed out after 30000ms`. 40% errors. In the release: "virtual threads switched on, for more speed".

Proposal: pool from 30 to 300.

## 2. Look, before

Three thread pictures, ten seconds apart. Who holds the 30 connections?

```
30 x  OrderService.place -> PaymentClient.charge -> socketRead
```

All 30 wait for the **payment provider**. With a transaction open.

```java
@Transactional
public Order place(Cart cart) {
    Order order = repository.save(Order.from(cart));
    Receipt receipt = payment.charge(order);      // 0.8 s, sometimes 20 s
    order.paid(receipt);
    return order;
}
```

## 3. Calculated

```
connections needed = orders a second x time in the transaction
normal:   12 x 0.9 s  = 11
evening:  35 x 0.9 s  = 32    above 30
```

So it was nearly too much before. And why does it break **now**?

Before: 200 threads in Tomcat. More than 200 requests at once had to wait outside. Now with virtual threads: nobody waits outside. 2,000 requests are inside, 30 have a connection, 1,970 wait 30 seconds for one, and then get an error. Among them also those who only want to **look** at products.

The pool with 300? The database has 16 cores. With 300 busy connections, it would have been the next one to fall.

## 4. Within ten minutes

Back to the version before? It contains a repair for the tax that is needed. So with a yes: virtual threads off (a setting), `connection-timeout` 3 s. Errors from 40% to 2%.

## 5. The right repair

The money and the database cannot be in one transaction anyway. If the program dies after `charge` and before `commit`: paid, and no order. In the list of the provider: 7 such cases this year. Nobody knew where they came from.

```java
public Order place(Cart cart) {
    Order order = orders.create(cart);                         // transaction 1: state OPEN, 15 ms
    Receipt receipt = payment.charge(order, order.id());       // no transaction. Key against doing it twice
    return orders.markPaid(order.id(), receipt);               // transaction 2, 10 ms
}
```

`orders` is **another** class. Otherwise `@Transactional` would do nothing.

And a job each minute: orders that have been `OPEN` for more than 5 minutes -> ask the provider with the same key -> finish them or cancel them.

## 6. Afterwards

```
35 x 0.025 s = 0.9 connections on average
```

| | Before | After |
|---|---|---|
| Connections used, evening | 30 of 30 | 3 of 20 |
| p95 order | 6.1 s | 1.1 s |
| p95 look at a product | 2.4 s | 40 ms |
| Paid without an order | 7 a year | 0, and the job has repaired 2 |

Virtual threads on again, now with a limit of 60 at the payment client (`Semaphore`), because the provider allows 80.

## 7. What stays

- A rule in ArchUnit: no class with the name `...Client` in a `@Transactional` method. It found 4 more
- Alarm: waiting for a connection above 100 ms. It would have come half a year before

## What to notice

- Virtual threads did not make the fault. They took away the queue that had hidden it.
- A larger pool would have moved the pain to the database.
- Behind the speed stood a question of money: 7 customers had paid for nothing.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

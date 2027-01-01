# Example: where were the 3.4 seconds?

*Made up. The arithmetic is real.*

## 1. The dispute

"Cart is slow", p95 3.4 s. Five teams in one call. Each one shows its own dashboard:

| Service | Its own p95 |
|---|---|
| Gateway | 3.4 s ("we only wait") |
| Cart | 3.3 s ("we only wait too") |
| Price | 40 ms |
| Stock | 35 ms |
| Customer | 60 ms |

Everybody is right, and nobody is guilty.

## 2. One complete trace

Two days of work: automatic parts in all five. The first trial: gateway and cart are there, price and stock have **own** traces. The thread breaks at the cart. Cause: it uses an old HTTP library, for which there was no ready-made part. Header passed on by hand, 6 lines.

Then a slow one:

```
gateway  GET /cart                                             3,410 ms
  cart   GET /cart                                             3,385
    customer  GET /customers/{id}                                 58
    price     GET /prices/{sku}                                   38     x 42, one after the other
    stock     GET /stock/{sku}                                    33     x 42, one after the other
    (empty)                                                       ...
```

Calculated: 42 x 38 = 1,596. 42 x 33 = 1,386. Together with 58: 3,040 ms. Missing: 3,385 - 3,040 = **345 ms**.

Each single call is quick. There are 84 of them. That is why no dashboard was red.

## 3. And the 345 ms?

An empty space at the **beginning**, before the first call. What happens there? Compared with a quick request: no empty space. Attribute `shop.cart.items`: 42 and 3.

Two spans by hand: `load cart`, `check rules`. New trace: `check rules` 340 ms. It reads a file with rules, **for each item**, from the disk: 42 x 8 ms = 336.

## 4. Repair

| Change | Before | After |
|---|---|---|
| Price: one question for all articles | 1,596 | 52 |
| Stock: the same, **at the same time** as price | 1,386 | 0 more (48, in parallel) |
| Rules: read once at the start | 336 | 0.1 |
| Customer, also in parallel | 58 | 0 more |

The longest of the three parallel ones counts: customer 58. So 58 + some = 85 ms.

p95 of the cart: 3.4 s before, **0.19 s** after. Why not 85? p95 also has large carts and waiting at the gateway.

## 5. One thing nobody had asked

In the same trace: `price` itself asks the database twice for each article, and the second time for a field that was removed in 2023. 42 useless questions for each cart. At 90 carts a second in the evening: 3,780 a second. Database of the prices afterwards: processor from 61% to 35%. A planned larger machine was cancelled.

## 6. What to keep?

5 million requests a day, 60 spans each. All: 300 million a day. Chosen: errors, slower than 1.5 s, 5% of the rest = about 17 million. For this team: 140 a month.

And an alarm of a new kind: **more than 30 equal spans in one trace**. It has found two other places in two months, before a customer did.

## What to notice

- Five correct dashboards, and no answer. One trace, and after ten minutes it was clear.
- The empty space told something too.
- The comparison with a quick one showed which attribute matters.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

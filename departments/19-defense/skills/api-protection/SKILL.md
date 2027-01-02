---
name: api-protection
description: "Protects interfaces against abuse: limits for each user and action, size and cost of requests, bots, webhooks, keys for partners, business flows that can be misused, and a clear answer under overload. Use for rate limits, 429, scraping, coupon or sign-up abuse, expensive endpoints, GraphQL limits, API keys, webhook signatures, or an interface that will be opened to partners."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# API protection

Most interfaces are not broken, they are **used** in a way no one planned: ten thousand times, with a page size of a million, or by a program that buys every ticket. This skill sets limits that real people never notice, makes expensive requests cheap or impossible, and gives partners their own keys.

## When to use

- An interface is opened to an app, partners or the public
- Someone copies all your data, or creates hundreds of accounts
- One endpoint is expensive, and the bill or the database shows it
- Webhooks arrive, and no one checks who sent them
- Limits exist and hit the wrong people
- Not for who may see which record. That is `access-design`, and it comes first

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Reading logs, counting, designing limits | A limit that refuses real requests |
| A limit that only writes to the log | Blocking a partner or a customer |
| Load tests against your own copy | Load tests against shared or live systems |

## Steps

### 1. List the ways in

Each route with four columns: who calls it, how often on a normal day, what one call costs (time, money, messages), and what happens if someone calls it 10,000 times. Old versions and the routes of the phone app belong to the list.

### 2. Mark the three kinds

| Kind | Examples | Main protection |
|---|---|---|
| Expensive | Search, export, AI answers, messages, pictures | Cost limit for each user, queue |
| Guessable | Login, codes, vouchers, "is this name free?" | Few tries for each target, same answer |
| Worth something in large numbers | Tickets, free trials, reviews, price lists | Limits on the business: 4 tickets for each person |

### 3. Limit the size of everything

Body, number of items, page size, depth, file, time. Set a maximum on the server and apply it even if the caller asks for more:

```python
limit = min(int(args.get("limit", 50)), 100)
```

For GraphQL add depth and cost, and switch off combining hundreds of questions in one request.

### 4. Choose what a limit counts

Count by the thing an attacker cannot change for free: the account, the partner key, the target. The network address is only a helper, because offices and mobile networks share one. How to choose numbers: [limits](references/limits.md).

### 5. Write the limit to the log first

Run it for two weeks without refusing. Look at who would have been hit. Then set it at about three times the busiest normal user, and refuse.

### 6. Answer well

429 with `Retry-After`, a short text that says what to do, and headers with the remaining number for partners. Never an empty 500. Under overload, refuse early and keep the important flow alive: orders before recommendations.

### 7. Give programs their own keys

One key for each partner and purpose, with few rights, an end date and a way to change it without a break. Store only a hash. For webhooks check the signature over the **raw** body, the time, and the number of the event, so that it cannot be sent twice.

### 8. Watch and adapt

An alarm for refused requests by account, and for cost by the hour. Once a month: who reached a limit, and was it right?

## Done when

- Each route has a maximum for size and number
- The guessable ones answer equally and count by target
- A partner key can be changed without a break, and this was tried
- The most expensive route was called 10,000 times in a copy, and nothing else got slow

## Common mistakes

- One limit for everything: too tight for the list, too wide for the login.
- Counting only by address.
- Limits at the gateway, and a second way around it.
- Repeating requests without a key, so that a payment happens twice.
- A limit without a message. People then think you are broken, and try more.

## Files

| Open | When |
|---|---|
| [references/limits.md](references/limits.md) | Numbers, algorithms, headers, keys, webhooks |
| [references/failures.md](references/failures.md) | Real people are blocked, or abuse gets through |
| [references/example.md](references/example.md) | A price list that was copied every night |

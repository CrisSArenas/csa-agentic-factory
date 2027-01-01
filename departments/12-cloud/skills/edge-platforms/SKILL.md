---
name: edge-platforms
description: "Chooses, builds and repairs applications on Vercel, Cloudflare, Netlify and Fly.io: functions, caching, edge storage, regions, environment variables, previews, limits and surprise bills. Use when deploying a Next.js or other web app, for stale pages, function timeouts, slow pages with a database far away, Workers, KV, D1, R2, Durable Objects, a bill that exploded, or when deciding between these and a large cloud."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Edge platforms

These platforms take away the servers, and give back speed: from code to the world in a minute. The price is hidden in three places: where your **data** is, what is kept in which **cache**, and what happens to the bill when a machine visits you a million times.

## When to use

- A website or web program should go online without own servers
- Pages are old, or show things of somebody else
- Functions are too slow, or are cut off
- Cloudflare storage: KV, D1, R2, Durable Objects
- The bill, limits, previews, moving away
- For React itself: the frontend skills. For large systems: `aws-architecture` and its sisters

## Safety first

| Free to do | Needs a yes |
|---|---|
| Local work, previews, reading logs and use | Release to production, domains, DNS |
| | Environment variables of production, clearing the cache for all, paid additions |

Previews are on the internet. Protect them, and **never** connect them with the production database.

## Steps

### 1. Does it fit?

| Good | Not good |
|---|---|
| Websites, shops, programs with a normal API | Work that lasts for hours |
| Traffic that comes and goes | Constant heavy computing. Servers are cheaper |
| Small teams without operation | Old programs that need a disk or a certain system |

### 2. Where is the data?

This is the most important question. A function in 300 cities, with a database in Frankfurt, and eight questions for a page: each question flies around the world.

```
time = number of questions one after the other x way there and back
8 x 180 ms = 1,440 ms from Sydney
```

**Put the function beside the database**, and the cache beside the visitor. Or ask all at once.

### 3. Each page gets one kind

| Kind | For | Fresh |
|---|---|---|
| Static | The same for all, changes with releases | With each release |
| Static, renewed (ISR, `stale-while-revalidate`) | The same for all, changes sometimes | By time, or when something changes |
| For each visit | With a login, cart | Always |
| Static frame, with live parts | Mostly the best | Both |

Write it into a table, for each route. What nobody decided, the framework decides, and it changes that between versions.

### 4. Storage

See [decisions](references/decisions.md): what may be a minute old, and what must be right?

### 5. Secrets and stages

Three sets of variables: production, preview, development. Everything that begins with `NEXT_PUBLIC_`, `VITE_` or `PUBLIC_` is readable for **everybody**.

### 6. Limits

Time, memory, processor time, size of the request, size of the package. A table with sources is in [decisions](references/decisions.md). Longer work: a queue, or the workflow service of the platform.

### 7. Money, before the release

- An alarm **and** a stop. Most budgets only send a mail. Switch on the stop, if being offline is better for you than the bill. Decide it beforehand.
- Large files and pictures: a storage without a price for traffic, or a CDN in front.
- Robots: rules at the entrance. Each visit of a robot to a page "for each visit" costs like a human.

### 8. Release

Preview with its own data -> tests against the preview address -> production -> look for 10 minutes -> going back is a click. Changes of the database: always so that the old version still works.

### 9. Prove it

From another part of the world: time to the first byte. Twice: is it from the cache (`cf-cache-status`, `x-vercel-cache`)? With two users, side by side: does each see only his things?

## Done when

- Each route has a kind, and the headers show it
- Times from two parts of the world are written down
- Alarm and stop are set, and the decision has a name
- Going back was tried

## Common mistakes

- Calling a page "for each visit", because of one line that reads a cookie.
- Each copy of a function opens its own connection to PostgreSQL. Use a pooler.
- KV for numbers that must be right.
- A preview that writes into production.
- Being surprised that the bill has no limit.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Platform, storage, limits, leaving |
| [references/failures.md](references/failures.md) | Stale, slow, cut off, expensive |
| [references/example.md](references/example.md) | 96 dollars became 2,100 |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

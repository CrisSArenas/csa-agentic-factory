# Edge platform decisions

## Which one?

| | Strong | Look at |
|---|---|---|
| Vercel | Next.js, previews, working together | Price for traffic and functions at large numbers |
| Cloudflare | Price, traffic out is free, storage and queues at the edge, protection | Its own runtime: not every package works. 128 MB for each worker |
| Netlify | Simple sites, forms, previews | Fewer things for large programs |
| Fly.io | Your container, near the visitors, with a disk | More to care for. The database is partly yours |
| Large cloud | Everything | More work for the same website |

Two simple rules. A team that lives in Next.js and has normal traffic: Vercel. Much traffic, large files, or several small services: Cloudflare. For new things, Cloudflare recommends Workers with static files, and no longer Pages.

## Limits that hurt

Read on 2027-01-01. They change. Look again.

| | Vercel (Fluid compute) | Cloudflare Workers (paid) | Netlify |
|---|---|---|---|
| Longest run | 300 s, up to 800 s in Pro and Enterprise | No limit for waiting. **Processor time** 30 s, up to 5 min | 60 s. In the background: 15 min |
| Memory | 2 GB, up to 4 GB | 128 MB | 1 GB |
| Calls to others for one request | | 10,000 | |
| Cost of waiting | Small: processor is counted apart | None | |

"Processor time" is not "time". Waiting for a database does not count. Calculating pictures or passwords does.

## Storage at Cloudflare

| Need | Take | Because |
|---|---|---|
| Settings, pages, sessions: read often, seldom written | KV | Very quick. A change may need a minute until it is seen everywhere |
| Files | R2 | No price for traffic out. Speaks S3 |
| Small SQL, for each customer one | D1 | At most 10 GB for a database. Many small ones are the idea |
| Something must be **right**, and one after the other: counter, seat, chat room | Durable Objects | One place in the world for each object |
| Your existing PostgreSQL or MySQL | Hyperdrive | Keeps connections open, and remembers answers |
| Do it later | Queues, Workflows | |
| A program that does not fit | Containers | Beside the worker |

The test question: "If two people press at the same moment, what may happen?" If the answer is "nothing may go wrong": not KV.

## Database for Vercel and Netlify

A managed PostgreSQL with a pooler (Neon, Supabase, RDS with proxy and others). **The same region** as the functions. Set the region of the functions by hand. The default is mostly in the east of the USA.

## Protecting previews

Login of the platform in front. Own database, mostly a branch or a copy **without** real people. Own keys for payment (test mode). Search engines out (`noindex`).

## How do I get away again?

| Bound by | Loosen it |
|---|---|
| Functions in the style of the platform | Keep the core as normal code. The edge only passes on |
| KV, Durable Objects | A small layer in your code. Honest: Durable Objects are difficult to replace |
| ISR, pictures | Exists elsewhere too, with work |
| Domain and DNS | At a separate registrar |

Once a year: can it be built as a container? `next build` with `output: standalone`, and it runs? Then you can leave.

## Checked

Checked on 2027-01-01: [Vercel functions](https://vercel.com/docs/functions/limitations), [Vercel budget and stop](https://vercel.com/docs/spend-management), [Vercel ISR](https://vercel.com/docs/incremental-static-regeneration), [Workers limits](https://developers.cloudflare.com/workers/platform/limits/), [Cloudflare storage](https://developers.cloudflare.com/workers/platform/storage-options/), [D1](https://developers.cloudflare.com/d1/platform/limits/), [KV](https://developers.cloudflare.com/kv/concepts/how-kv-works/), [R2 prices](https://developers.cloudflare.com/r2/pricing/), [from Pages to Workers](https://developers.cloudflare.com/workers/static-assets/migration-guides/migrate-from-pages/), [Netlify functions](https://docs.netlify.com/build/functions/configuration/), [Fly.io settings](https://fly.io/docs/reference/configuration/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

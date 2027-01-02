# 12 Cloud

AWS, Azure, Google Cloud, and the platforms at the edge. Numbers before products, short identities instead of keys, and a price before it is built.

**Something is broken right now?** `aws-operations`, `azure-operations`, `gcp-operations` or `edge-platforms`. **A key was published?** `cloud-identity`, and switch it off first.

| You want to | Use |
|---|---|
| Build the base: accounts, login, rules, logs | `landing-zone` |
| Design a system on AWS | `aws-architecture` |
| Find a fault on AWS | `aws-operations` |
| Design a system on Azure | `azure-architecture` |
| Find a fault on Azure | `azure-operations` |
| Design a system on Google Cloud | `gcp-architecture` |
| Find a fault on Google Cloud | `gcp-operations` |
| Run a web app on Vercel, Cloudflare, Netlify or Fly.io | `edge-platforms` |
| Understand and lower the bill | `cloud-cost` |
| Give the right rights, and get rid of keys | `cloud-identity` |
| Move in, between, or out | `cloud-migration` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the cloud-lead agent. We want to run WHAT, with HOW MANY users, for at most HOW MUCH a month.

> Use the cloud-identity skill. I get AccessDenied for WHAT. Do not repair it with a star.

> Use the cloud-cost skill. The bill jumped on DATE. Show me the ten largest differences.

> Use the aws-operations skill. Since TIME, our app answers slowly. Only read for now.

## The agents

| Agent | Job |
|---|---|
| `cloud-lead` | Leads cloud work: turns a wish into numbers, picks the provider and the service level that is really needed, splits projects between the cloud specialists, and guards cost, rights and the way back. |
| `aws-specialist` | Designs, runs and repairs systems on AWS with reading commands first. |
| `azure-specialist` | Designs, runs and repairs systems on Azure with reading commands first. |
| `cloud-cost-specialist` | Explains and lowers cloud bills on AWS, Azure and Google Cloud without breaking anything: differences, waste, sizes, traffic, logs, commitments, labels, budgets and cost for each customer. |
| `cloud-identity-specialist` | Designs, reviews and repairs rights in AWS, Azure and Google Cloud, without long keys. |
| `edge-platform-specialist` | Builds and repairs web applications on Vercel, Cloudflare, Netlify and Fly.io: functions, caching, regions, edge storage, previews, limits and bills. |
| `gcp-specialist` | Designs, runs and repairs systems on Google Cloud with reading commands first. |

## Scripts

Plain Python without extra packages. They read files, and never talk to a cloud:

| Script | Question |
|---|---|
| `policy_check.py` | Which lines of this AWS policy are dangerous? |
| `cost_diff.py` | Why is this bill higher than the last one? |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `SAVINGS.md` | `cloud-cost` |
| `MOVE-NIGHT.md` | `cloud-migration` |
| `ACCOUNT-REQUEST.yaml` | `landing-zone` |

## Install only this department

In Claude Code:

```
/plugin install csa-cloud --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

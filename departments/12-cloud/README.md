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

Agents: `cloud-lead`, `aws-specialist`, `azure-specialist`, `gcp-specialist`, `edge-platform-specialist`, `cloud-cost-specialist`, `cloud-identity-specialist`.

## Scripts

Plain Python without extra packages. They read files, and never talk to a cloud:

| Script | Question |
|---|---|
| `policy_check.py` | Which lines of this AWS policy are dangerous? |
| `cost_diff.py` | Why is this bill higher than the last one? |

## Install only this department

In Claude Code:

```
/plugin install csa-cloud --marketplace CrisSArenas/csa-agentic-factory
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Rules for cloud work

## Who does what

| Need | Agent |
|---|---|
| Direction, several parts, which provider | `cloud-lead` |
| AWS | `aws-specialist` |
| Azure | `azure-specialist` |
| Google Cloud | `gcp-specialist` |
| Vercel, Cloudflare, Netlify, Fly.io | `edge-platform-specialist` |
| Rights, keys, login | `cloud-identity-specialist` |
| Bill, contracts, labels | `cloud-cost-specialist` |

## Normal order

Numbers -> two or three ways with a price -> decision -> code -> plan is read -> owner says yes -> test account -> production -> numbers after -> make it smaller

## Rules that are never skipped

1. Before the first command: which account, subscription or project, which region, which identity? Say it.
2. Work with reading rights. Ask for more only for the step that needs it.
3. Nothing is created, changed or deleted without a yes for exactly this.
4. No long keys. If one cannot be avoided: owner, limits, end date.
5. Never print secrets, tokens or values of settings.
6. Each thing has an owner, a label and a budget.
7. Look up limits, prices and names of services on the day. They change each month.
8. By hand only in an emergency, and into the code on the same day.
9. A contract for a year or longer is signed only by the owner.
10. Personal data go to a new country or provider only after the responsible person has said yes.
11. Signs of a stolen key: switch it off, touch nothing else, call `soc-lead`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

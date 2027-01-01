# Releasing

## Version numbers

[Semantic Versioning](https://semver.org/): `MAJOR.MINOR.PATCH`.

| Change | Raise |
|---|---|
| Users have to change something | MAJOR |
| New, and everything old works | MINOR |
| Repair | PATCH |

In doubt ask: "Could an update without reading break something for somebody?" Yes means MAJOR. For a website or a service, a date or the commit is enough.

## Changelog

For people, and not a copy of the commits. Form after [Keep a Changelog](https://keepachangelog.com/):

```markdown
## 2.4.0 - 2027-01-15
### Added
- One coupon for each order.
### Changed
- **You have to act:** `total` is now in cents. Divide by 100.
### Fixed
- Orders at midnight got the date of the day before.
### Security
- Coupons of other customers are refused. Please update.
```

The most important things first. What the user has to do stands in the first words.

## Build once

```
commit -> build -> [thing with a checksum] -> test system -> production
```

The same thing moves on. Only settings are different. If you build again for production, you get other packages or another time, and the tests were about something else.

## Kinds of releases

| Kind | Particularly check | Way back |
|---|---|---|
| Website, service | Settings, migrations, cache | Start the previous version |
| Package for others | Contents (`npm pack --dry-run`), license, version | Usually only a new version. Deleting is seldom possible |
| App in a store | Approval takes days | Stop the distribution, new version |
| Database | Old and new version at the same time | Often only forward, see `schema-change` |
| Settings, switches | Who changes them, is it recorded? | Previous value |
| Infrastructure | Read the plan: what is **deleted**? | Previous state, with care |

*Checked on 2027-01-01: [semver.org](https://semver.org/), [keepachangelog.com](https://keepachangelog.com/).*

## The question to the owner

> Release of 2.4.0 (commit 4f2a91c) to all customers, today at 14:00. New: coupons. Risk: wrong totals. Way back: previous version, 4 minutes, tried yesterday. Miriam and I will watch until 16:00. May I?

The owner only has to say yes or no. Everything needed stands there.

## Looking afterwards

| When | What |
|---|---|
| At once | Version on the page or at `/version`, the main task done by hand |
| 15 minutes | Errors, speed, queues, compared with before |
| 1 hour | Number of orders, sign-ins: is something **missing**? |
| Next day | Night jobs, mails, reports |

Missing things make no error. Therefore compare amounts, and not only errors.

## A good time

When the people who can repair it are there, and few users are. Not before holidays, and not at the same time as a change by others. If Friday evening is dangerous, then often the way back is missing. This is the better thing to repair.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

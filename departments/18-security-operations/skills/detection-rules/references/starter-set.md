# The first 20 rules

For a company with a common login, cloud, and laptops. Chosen by: happens often, hurts much, can be seen, rings seldom. Take them in this order. Each one with steps and a trial.

## Login and accounts

| # | Behavior | Look at |
|---|---|---|
| 1 | New second factor for an account, within an hour after a login from a new place | Login service |
| 2 | Login with device code, if nobody needs it | The same |
| 3 | Somebody consents to an app that may read mail or files | Audit |
| 4 | Many accounts, few passwords each, from one place. **And** one success | Sign-ins |
| 5 | Emergency account was used | Each time |
| 6 | New member in one of the ten most powerful groups or roles | Directory, cloud |
| 7 | Exception or change at the rules for login | Audit |

## Mail

| # | |
|---|---|
| 8 | Rule that hides or forwards to outside |
| 9 | One account sends ten times more than normal |

## Cloud

| # | |
|---|---|
| 10 | Logs switched off or changed |
| 11 | New long key for an account, or key used from a new country |
| 12 | Storage or database opened to the world |
| 13 | Machines in a region that is never used |

## Machines

| # | |
|---|---|
| 14 | Protection (EDR, antivirus) switched off or removed |
| 15 | Shadow copies or backups deleted |
| 16 | Office, mail or browser starts a shell or script |
| 17 | New tool for remote help that is not on the list |
| 18 | Server connects to a place in the world where it has never been |

## Baits

| # | |
|---|---|
| 19 | Key in a file `backup-keys.txt`: used |
| 20 | Account `svc-sqladmin-old`: any login |

## Each with a counter

```
| rule | 30 days: rang | real | minutes until looked at | last tried on purpose |
```

Below 20% real over a month: repair or take away. Never rang **and** not tried for 90 days: unknown, and not "good".

## What is left out on purpose?

- Each failed login, each port scan from the internet. Happens all day.
- "Impossible travel" alone. VPN and phones make it worthless. As a point, yes.
- Lists of bad addresses as an alarm. For looking backwards.

After these 20, the next ones come from: your own incidents, what your industry meets, and hunts.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

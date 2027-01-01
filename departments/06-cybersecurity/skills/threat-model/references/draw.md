# The picture

On a board, by hand, everybody around it. One draws, the others correct.

```
 patient --------> web ------> api ----> database ---> backup (other provider)
 (phone)            |           |  \
                    |           |   --> mail service (foreign)
 doctor's desk -----+           |
                                +-----> files (letters)
 support ---> admin page -------+
 pipeline ---> everything
 == border: internet | == border: practice A / practice B | == border: us / foreign
```

## For each arrow

What flows, who begins, how does one prove who one is, encrypted? For each store: what is in it, for how long, who can read it?

## What is forgotten

| | |
|---|---|
| Administration, support tools | Can do everything, badly protected |
| Backups, exports, copies for analysis | Same data, fewer locks |
| Pipeline, keys for deploying | |
| Test system with real data | |
| Mail: links for resetting, attachments | |
| Foreign services: what do they get? | |
| Calls from behind: webhooks, imports | |
| Old interface, old app | |
| Person at the telephone | "I have forgotten my number" |
| Logs | |

Ask: "How does somebody of us look at the data, if there is trouble on a Sunday?" This arrow is missing nearly always.

## Plan and reality

Compare with what runs: list of open addresses, routes in the code, firewall, rights in the cloud. Half an hour. Differences are finds.

## How fine?

Ten boxes. Larger: cut it at borders, one picture each. A box that nobody can explain gets a question mark, and somebody who finds out.

## Attackers

| | Already has | Wants |
|---|---|---|
| Customer | Account | Look at others, pay less |
| Fraudster | 1,000 accounts, stolen cards | Money |
| Criminals without a target | Lists of passwords, scanners | Anything that can be sold or encrypted |
| Former employee | Knowledge, perhaps access | Revenge, customer list |
| Present one | Rights | Curiosity (neighbor, celebrity) |
| Partner taken over | His key | Your data |
| Thief of a laptop | Open sessions | |

And: nobody at all. Mistake, fire, provider is gone.

## Check the picture

Let somebody who was not there explain it aloud, following one way with the finger: "The patient clicks, then ...". Where they hesitate, something is missing or wrong. Then take a photo, and write the date on it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# The picture

On a board, by hand, everyone around it. One draws, the others correct.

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

What flows, who begins, how do people prove who they are, encrypted? For each store: what is in it, for how long, who can read it?

## What is forgotten

| | |
|---|---|
| Administration, support tools | Can do everything, badly protected |
| Backups, exports, copies for analysis | Same data, fewer locks |
| Pipeline, keys for deploying | Who can change what runs there? |
| Test system with real data | Same protection as the real one? Usually not |
| Mail: links for resetting, attachments | Who can read or trigger them? |
| Foreign services: what do they get? | Only the fields they need? |
| Calls from behind: webhooks, imports | How do we know who is calling? |
| Old interface, old app | Does it have the same checks? |
| Person at the telephone | "I have forgotten my number" |
| Logs | Do they contain secrets or personal data? |

Ask: "How does someone of us look at the data, if there is trouble on a Sunday?" This arrow is missing nearly always.

## Plan and reality

Compare with what runs: list of open addresses, routes in the code, firewall, rights in the cloud. Half an hour. Differences are finds.

## How fine?

Ten boxes. Larger: cut it at borders, one picture each. A box that nobody can explain gets a question mark, and someone who finds out.

## Attackers

| | Already has | Wants |
|---|---|---|
| Customer | Account | Look at others, pay less |
| Fraudster | 1,000 accounts, stolen cards | Money |
| Criminals without a target | Lists of passwords, scanners | Anything that can be sold or encrypted |
| Former employee | Knowledge, perhaps access | Revenge, customer list |
| Present one | Rights | Curiosity (neighbor, celebrity) |
| Partner taken over | His key | Your data |
| Thief of a laptop | Open sessions | Money, or access to other systems |

And: nobody at all. Mistake, fire, provider is gone.

## Check the picture

Let someone who was not there explain it aloud, following one way with the finger: "The patient clicks, then ...". Where they hesitate, something is missing or wrong. Then take a photo, and write the date on it.

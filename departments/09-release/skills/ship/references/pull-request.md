# A pull request that gets read

## Size

Up to about 200 changed lines are read properly. From 400 on, people skim. Cut it like this:

1. Moves and renames, without new behavior
2. Preparation that is harmless on its own
3. The new behavior
4. Taking away the old things

Each part can go live alone. If not, put it behind a switch, see `rollout`.

## Commits

One thought for each commit. The first line says what the change does, in up to about 70 characters. Then an empty line, then the reason.

```
Refuse coupons of other customers

The check compared only the code. Anybody who knew a code could use it.
Now the coupon is loaded together with the customer.
```

Follow the form that the project uses. Look at the last twenty commits.

## The text

```markdown
## What
Customers can use one coupon for each order.

## Why
Ticket 482. The support enters coupons by hand, about 30 each day.

## Proof
- `npm run check`: 611 passed, commit 4f2a91c
- Tried by hand: expired, unknown, someone else's, twice
- Pictures: before / after

## Risk and way back
Changes the total of an order. Back: take back this commit.
The new column stays, and does not disturb the old version.

## Look here first
`coupons.py:30-60`: the order of the checks
```

Empty headings are deleted. For three changed words, one sentence is enough.

## What does not belong in it

- Names, mails or numbers of customers, also not in pictures
- Keys, internal addresses, if the project is public
- "Various improvements"
- Claims without proof: "much faster"

## Before you ask others

1. Read it yourself in the view of the reviewer
2. Explain with a comment what looks strange there. Better: put it into the code
3. Checks are green. Otherwise mark it as a draft
4. Ask two people at most, by name. "Somebody" means nobody

## During the review

| Comment | You do |
|---|---|
| Right | Repair, answer with the commit |
| Wrong | Explain with a proof, without getting loud |
| Not in this change | Create a task, and name it |
| You do not understand it | Ask for an example |

New commits instead of rewritten ones, as long as somebody is reading. Otherwise nobody can see what is new.

## Merging

Use the way of the project: one commit for each pull request, or all of them. Only merge your own change if the rules allow it and the needed yes is there. Afterwards delete the branch, and check that the main branch is green.

## Pull requests by agents

Say that an agent wrote it, if the project wants to know this. Ask for the real output of the commands, and not for "tests pass". Compare the files which were changed with the order: what else came along?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

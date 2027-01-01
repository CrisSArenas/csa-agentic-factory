---
name: data-privacy
description: "Handles personal data with care: finds where it is, asks whether it is needed, hides or groups it, limits who sees it, sets end dates, deletes one person everywhere, and keeps it out of tests, logs and prompts. Use when tables contain names, emails, locations, health or payment details, before sharing, exporting or training on data, for deletion requests, or when somebody says the data is anonymous."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Data privacy

Behind each row is somebody who has trusted you. Once data has left, nobody can bring it back. The safest data is the one that you never stored, and the second safest the one that is already deleted. All else (masking, rights, encryption) makes smaller what remains. And "anonymous" is a claim that is mostly wrong: take out the name, and birthday, postcode and gender still point at one person.

## When to use

- Names, mails, addresses, numbers, places, payments, health, children
- Data shall be shared, exported, or given to a model
- Somebody demands to see or delete their data
- "It is anonymous, isn't it?"
- Real data for tests

Evidence for frameworks: `compliance-mapping`. Leak has happened: `security-incident`. Which law holds, and what it demands: a lawyer. **This is no legal advice.**

## Safety first

| Free to do | Needs a yes |
|---|---|
| Looking at names of columns, counting | Looking at contents of persons |
| | Each new place, each export, each new service that gets data |
| | Deleting: cannot be undone |

Never put real persons into reports, tickets or prompts. In examples: invented ones.

## Steps

### 1. Where is it?

Table, column, file, log, mail, tool of others, model, backup. [Searching](references/find.md). For each: what for, who, until when, where does it go?

### 2. Do we need it?

Ask for each column. "Might be useful one day" = no. Birthday: or is "over 18" enough? Exact place: or the city?

### 3. Hide what remains

Group, cut off, replace by a random number with a separate table. What each one really protects: [hiding](references/hide.md).

### 4. Who may see it?

By task, and not by position. Most need sums. Persons only for support, and there one at a time, and written down who has looked.

### 5. End date

For each kind of data a time, and a **job** that does it. Without a job, it is a wish.

### 6. One person

Find all, give out all, delete all. Try it from the beginning to the end with an invented customer. [Requests](references/requests.md).

### 7. Elsewhere

Real data out of tests, logs, error reports, analysis tools, prompts. Each of them is a copy without rules.

### 8. Giving it on

To whom, what for, which columns, until when, what happens afterwards, contract? Check the groups before: is there one with fewer than N persons?

### 9. Write it down

A table with one line for each kind. That is mostly the basis of what the law asks for, too.

## Done when

- The list exists, with reason, owner, end date
- A complete deletion was **tried**, and searched for afterwards
- No real persons in tests and logs, checked with a search
- What is given on has no small groups

## Common mistakes

- Mails hashed, and called anonymous.
- Production copied onto a laptop, "only quickly".
- Deleted in the database, and not in search, warehouse, newsletter tool.
- Asking for a birthday, to send a voucher.
- End dates on paper, and data from 2014 in the table.

## Files

| Open | When |
|---|---|
| [references/find.md](references/find.md) | Finding personal data |
| [references/hide.md](references/hide.md) | Masks, groups, small groups |
| [references/requests.md](references/requests.md) | Seeing and deleting, models, backups |
| [references/failures.md](references/failures.md) | It was in the log, somebody was recognized |
| [references/example.md](references/example.md) | "Anonymous" trips of rental bicycles |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

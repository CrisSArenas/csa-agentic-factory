---
name: exposure-review
description: "Finds everything of yours that strangers can reach from the internet, decides what may stay, and closes the rest in the right order. Use for an inventory of domains, servers, ports, storage and logins, after taking over a company or project, before an audit or launch, for 'what is open?', forgotten test systems, public buckets, or as a monthly check for new openings."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Exposure review

Attackers do not begin with your best-protected system. They begin with the one you forgot. This skill makes a complete list of what can be reached from outside, puts an owner to each line, and closes what no one needs. It looks only at your own things, and it reads. It does not test for weaknesses.

## When to use

- No one can say what is reachable from the internet
- A company, a team or an old project was taken over
- Before a launch, an audit or a large customer
- Once a month, to see what is new
- Not for the rules between inner networks. That is `network-security-review`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Reading your own DNS zones, cloud lists, bills, certificates | Anything that sends requests to an address range |
| Opening your own pages in a browser | Closing, moving or deleting something |
| Comparing lists with the script | Looking at systems of a supplier or a hosting company |

Only what belongs to you. An address that was yours last year may belong to a stranger today, so check the owner before you look at it.

## Steps

### 1. Write down what you believe

Ask three people to list what is open to the internet, without looking. Keep the lists. The difference to reality is the most convincing result of the whole review.

### 2. Collect from the sources that know

No single list is complete. Use at least five: DNS zones, the lists of each cloud account, public certificate logs, bills, and the settings of firewalls and balancers. Where each one is found: [sources](references/sources.md).

### 3. Make one table

Fill in [the form](assets/exposure.csv), one line for each thing that answers: address, what it is, owner, why it is open, since when, login yes or no, data behind it. An empty field is a finding.

### 4. Sort by the harm, not by the number

| Group | Examples | When |
|---|---|---|
| Now | Databases, administration pages, remote desktop, storage with personal data, all without a reason to be open | Today |
| This week | Test systems with real data, old versions without support, things without an owner | 7 days |
| Planned | Right things with a weak setting | With the next change |
| Stays | The shop, the page, the public interface | Written down with its reason |

### 5. Close in the right order

First make it unreachable, then wait, then delete. For each step one person says yes. Write down the time. If someone calls within two weeks, you have found the owner.

### 6. Prove it from outside

Use a connection that is not your office, such as a phone. What you closed must not answer, for IPv4 **and** IPv6. What stays must still work.

### 7. Keep the list alive

Store the table in git as the agreed state. Once a month collect again and compare:

```
python scripts/exposure_diff.py agreed.csv found.csv
```

It names what is new, what has gone, and what has no owner or reason. New things are either added with an owner or closed.

## Done when

- Every line has an owner, a reason and a date
- The group "now" is empty, and it was checked from outside
- The agreed list is in git, and the next comparison has a date
- You can say what was **not** looked at

## Common mistakes

- Looking only at the cloud accounts that everyone knows.
- Forgetting IPv6, old domains and services at providers.
- Closing something without telling anyone, on a Friday.
- Deleting at once. Two weeks of "unreachable" cost nothing and can be undone.
- A perfect list that no one compares again.

## Files

| Open | When |
|---|---|
| [references/sources.md](references/sources.md) | Collecting. Where hidden things are found |
| [references/decisions.md](references/decisions.md) | May it stay open? What is the better way? |
| [references/failures.md](references/failures.md) | The list is wrong, or something broke after closing |
| [references/example.md](references/example.md) | One review from start to end |
| [assets/exposure.csv](assets/exposure.csv) | The empty table |

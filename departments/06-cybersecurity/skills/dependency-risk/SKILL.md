---
name: dependency-risk
description: "Judges third-party packages before they are added and when audits turn red: need, real name and source, health, install scripts, whether a hole is reachable, order of updates, waiting time for fresh versions, lock files and accepted risks with an end date. Use before adding or updating a package, for long audit lists, after news about a compromised package, or to reduce how much foreign code runs."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Dependency risk

Most of the code in your product was not written by you. Each package brings its packages, and each one runs with your rights, on your computers, in your pipeline, at your customers. Two dangers, and they need **opposite** answers: known holes demand a quick update, hijacked packages punish a quick one. So you need a judgment for each case, and not "all red things away" or "always the newest".

## When to use

- Somebody wants to add a package
- Audit shows 140 entries
- News: "Package X was taken over"
- Updates lie around for a year, or come in blindly

Pipeline around it: `pipeline-audit`. Skills and plugins: `skill-scan`. Images: `container-images`. Holes in systems in operation: `vulnerability-management`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Looking up, listing, auditing | Adding, updating, deleting a package |
| | Installing something unknown: **installing already runs foreign code**, so in a closed place |

## Steps

A new package: 1 to 5. A red list: 6 to 10.

### 1. Need

What do we use of it? 20 lines of our own, or something that the language can do by now?

### 2. Is it the real one?

Name letter by letter, from the page of the maker, and not from memory or from a model: models invent names, and somebody registers them. [Checking](references/check.md).

### 3. Health

Last releases, who may publish, open security reports, how many packages it brings along, license.

### 4. What does it do when installing?

Install scripts, loaded files. Allow only known ones.

### 5. Decide, and add exactly this version

Lock file with check sums. Reason in the commit. A package without a reason is the first one to go when somebody tidies up.

### 6. Sort

For each: does it get **into the product**? Do we use this part? Can a stranger reach it with data? [Sorting](references/triage.md).

### 7. Order

| Reachable | Serious | |
|---|---|---|
| Yes | Yes | Today |
| Yes | No | This week |
| No | Yes | Next round, reason written |
| No | No | With the normal updates |

Already being exploited somewhere (list of known exploited ones): one step up.

### 8. Update, one at a time

Smallest version that repairs it. Read changes. Tests. Then the next.

### 9. Accept, with an end

"Not reachable, because only in tests. Ana, until 1 September."

### 10. Keep it small

Normal updates each week, in small portions, **some days after** they appeared. Unused ones away.

## Done when

- Each serious entry has a decision with a reason
- A clean installation from the lock file works, and gives the same
- New ones have been checked for name, scripts, and need
- Exceptions have an end

## Common mistakes

- `audit fix --force`, list green, program broken.
- Package by the name that a model proposed.
- Updated within the hour in which it appeared.
- Looked only at the direct ones.
- "Critical" taken from the list, without asking whether it can be reached.

## Files

| Open | When |
|---|---|
| [references/check.md](references/check.md) | A new package, name, scripts, commands |
| [references/triage.md](references/triage.md) | 140 entries: what counts? |
| [references/failures.md](references/failures.md) | No repair, taken over, cannot be updated |
| [references/example.md](references/example.md) | 63 entries, and a package with a similar name |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

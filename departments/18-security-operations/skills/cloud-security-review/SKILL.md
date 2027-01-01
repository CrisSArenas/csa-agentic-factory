---
name: cloud-security-review
description: "Reviews the security of AWS, Azure or Google Cloud accounts read-only: public exposure, who can become administrator, keys, logs, data, network, compute, pipelines and recovery, sorted by what an attacker could really do. Use for a cloud security audit, CIS benchmark or Prowler results, 'is our cloud secure', before a customer audit, after a merger, or to check one account after a leak."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Cloud security review

A tool finds 1,200 red points in ten minutes. An attacker needs **three** that fit together: something reachable, an identity on it, and a right that leads further. So a good review looks for ways, and not for points. The report has ten lines, and each begins with: "Somebody from outside can ..."

## When to use

- "Is our cloud safe?"
- Results of Prowler, Security Hub, Defender, Security Command Center, and nobody knows where to begin
- Before an audit, after a purchase of a company
- After a key was public
- Building the base: `landing-zone`. Writing rights: `cloud-identity`. An attack is going on: `security-incident`

## Safety first

| Free to do | Needs a yes, in writing |
|---|---|
| Reading settings with a reading role | Any active trial |
| Tools that only read | Reading **contents** of storage and secrets |

Role for reading settings, and not data (`SecurityAudit` and `ViewOnlyAccess`, `Reader` + `Security Reader`, `Security Reviewer`), for hours. The result is a map for attackers: encrypted, few readers.

## Steps

### 1. What is there, and what hurts?

All accounts, also forgotten ones (bill, domains, mail addresses). Ask the owner: which three things may never leak, never stop, never be deleted? The review goes from these backwards.

### 2. Quick look with a tool

```
prowler aws --severity critical high -M csv,html
```

As a start, and not as the report. Put equal things together.

### 3. From outside

What can everybody reach? Public storage, databases, machines with open administration, snapshots and images shared with all, functions without login, forgotten test pages, names that lead nowhere (`dns`). Look from outside **and** in the settings.

### 4. Who can become administrator?

The most important part. List in `cloud-identity`, decisions. For each identity that is reachable from outside (pipeline, web server, supplier): how many steps to everything?

### 5. Keys and secrets

Long keys: age, last use, owner. Secrets in settings of functions, start scripts of machines, parameters, git, images.

### 6. Data

Encrypted, versions, lock, who may read? Backup in another account, which nobody from here can delete?

### 7. Would one notice?

Logs on, everywhere, out of the account? Who gets the alarms? Trial: make a harmless new key, and count the minutes.

### 8. Ways

Put 3 to 7 together:

```
Somebody outside -> test page without login -> role of this function -> may read all secrets -> database of customers
3 steps. Needed: nothing. Would be noticed: no
```

### 9. Order

By: how easy x what happens x would one notice. Then **which single change cuts most ways**?

### 10. Report

One page for management, ten finds with proof, repair, owner, date. The list of the tool as an appendix. And what was **not** looked at.

### 11. Look again

After the repair, the same ways. Then as a rule that prevents it: organization policy, check in the pipeline.

## Done when

- Each find in the top ten was proven by settings, and understood by its owner
- The ways are drawn, with the change that cuts them
- The most important repairs were checked again
- What was not seen is written down

## Common mistakes

- 1,200 points as an Excel file to the team.
- A percentage as a goal. 92%, and one public backup.
- Only looking at the accounts that everybody knows.
- Forgetting the pipeline: it mostly may do everything.
- "Encrypted" as an answer. With a key that everybody may use.

## Files

| Open | When |
|---|---|
| [references/checks.md](references/checks.md) | The 40 questions that matter, for three clouds |
| [references/paths.md](references/paths.md) | Typical ways of attackers, and how to cut them |
| [references/failures.md](references/failures.md) | Reviews without an effect, wrong finds |
| [references/example.md](references/example.md) | 1,184 points and one test page |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

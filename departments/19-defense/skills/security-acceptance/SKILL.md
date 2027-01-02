---
name: security-acceptance
description: "Turns security promises into a short list in the repository, each with a test, an owner and a date, and uses it as a gate before a release. Use before launch, for acceptance of work by suppliers or agents, for 'is it secure enough to go live?', security requirements in a contract or tender, proof for customers and auditors, or to keep protections from disappearing."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Security acceptance

"Is it secure?" cannot be answered. "Do these 22 protections exist, and who has seen them work?" can. This skill writes the second list, connects each line with a test, and stops a release if a line is open. It proves what was promised. It does not look for unknown holes.

## When to use

- Before a launch or a large release
- A supplier or an agent delivers, and you must accept it
- A customer or auditor asks for proof
- Protections were lost during a rebuild
- Not for finding holes (`security-audit`) and not for building protections (`app-hardening`, `access-design`, `login-protection`, `api-protection`, `agent-defense`)

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Writing the list, tests in a test system | Accepting a line that is open |
| Reading code and settings | Tests against the live system |
| Saying "not proven" | Showing the list to someone outside. It also shows your gaps |

## Steps

### 1. Collect what was promised

Sources: threat model, contract, old incidents, and the "done when" parts of the defense skills. Write each as one sentence that can be **wrong**: "A customer who asks for a foreign invoice gets 404." Not: "Access is secure."

### 2. Cut it to what matters

Between 15 and 30 lines. Begin with things that cannot be undone: money, foreign data, administration, deletion. If a line would not stop a release, it does not belong here.

### 3. Give each line its proof

| Kind | Good for | Example |
|---|---|---|
| Test in the pipeline | Everything that can be tried by code | `tests/security/test_invoices.py` |
| Query | Settings and rights | "No account without a second factor": 0 rows |
| Trial by a person | Recovery, restore, telephone | Restored on 9 January by Jo, 38 minutes |
| Accepted risk | The honest rest | Reason, name, end date |

"We checked it" is no proof. A file, a command or a name with a date is.

### 4. See each test red

Switch the protection off in a branch. The test must fail. If it stays green, it tests something else. This step finds more mistakes than all others.

### 5. Store the list in the repository

Use [the form](assets/acceptance.json). One line for each promise, with owner, proof, date and how long the proof is valid.

### 6. Make it a gate

```
python scripts/acceptance_check.py acceptance.json --root .
```

It fails if a line has no proof, if the named test file does not exist, if a trial is too old, or if an accepted risk has passed its end. Run it in the pipeline before each release. The tests themselves run there anyway.

### 7. Decide, and sign

The owner of the product sees one page: proven, accepted with names, open. An open line means: repair, or a name that accepts it until a date. Not: "probably fine".

### 8. Keep it alive

A new feature adds lines **before** it is built. An incident adds the line that would have stopped it. Once a quarter: which line can go?

## Done when

- Each line has a proof that someone else can repeat
- Each test was red once
- The gate runs before a release, and it has refused one on purpose
- Accepted risks have a name and an end date

## Common mistakes

- 200 lines copied from a standard. No one reads them, and everything is "partly".
- Proof by the person who built it, in the hour before the release.
- Lines that cannot fail: "We follow best practices."
- Accepting a risk without an end date.
- Sending the full list to customers. Send the proven lines, and say honestly what is planned.

## Files

| Open | When |
|---|---|
| [references/lines.md](references/lines.md) | 30 ready sentences to choose from, and how to test them |
| [references/failures.md](references/failures.md) | The gate is green, and something happened |
| [references/example.md](references/example.md) | Accepting the work of a supplier |
| [assets/acceptance.json](assets/acceptance.json) | The form, with three filled lines |

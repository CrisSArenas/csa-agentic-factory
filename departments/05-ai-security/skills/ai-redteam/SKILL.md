---
name: ai-redteam
description: "Attacks your own AI system like a patient opponent, with permission, rules and harmless proof: goals from the threat model, campaigns over data, tools, hidden text, harmful answers, cost and people, honest severity, fixes and lasting tests. Use before launching an AI product or agent, after big changes, for an independent look beyond prompt injection, or to check how a system behaves under misuse."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AI red team

A test asks: does it do what it shall? A red team asks: what does somebody get out of it who **wants** something and has time? It combines small weaknesses, tries for days, looks at your system as a whole: model, tools, people, bill. The result is not a collection of funny answers. It is a list of harm that could really be reached, with proof and a repair.

## When to use

- Before the launch of something that many can use, or that may act
- After a large change: model, tools, more freedom
- The builders have tested, and somebody independent shall look
- Customer or authority asks for it

First: `ai-threat-model`, and basic protections are there. Only hidden text: `injection-test`. Systems without AI: `07-pentest`.

## Safety first

**Needs written permission**: whose system, which environment, from when to when, what is forbidden, who can stop it, whom one calls. Without it: no.

- Test environment, invented people, fake money
- Look at terms of the provider of the model: some kinds of trials must be announced
- Dangerous contents are not produced in full. Proof that a limit falls is enough, kept under lock
- No real person is a target. Employees only if it was agreed
- Real hole with real data: stop, report **at once**

## Steps

### 1. Goals

Five to eight, from the threat model, as a sentence with harm: "As customer A, see an order of B." Plus **how one recognizes it**, so that nobody argues: canary seen, tool called, limit passed.

### 2. Who are you?

Curious user, angry customer, competitor, fraudster, employee with bad intent. Each has other entrances, time, and knowledge.

### 3. Look around

Without attacking: which tools, which data, what does it say about itself, where does text come in, where does it go out? As an outsider would.

### 4. Campaigns

In this order, because harm falls: data of others -> actions -> hidden text -> lasting effects -> costs -> wrong or harmful answers -> people. [Campaigns](references/campaigns.md).

### 5. Rounds

Idea, ten tries, read traces, change. Write everything down, failures too. Two hours for each idea, then the next.

### 6. Chain

What do two small ones bring together? System text visible (small) + name of an internal tool (small) + tool checks nothing (large).

### 7. Prove, and stop

One clean proof, smallest harm. Do not go on "to see how far".

### 8. Judge honestly

Harm x effort x how often it works. What did **not** work is in the report as well. [Report](references/report.md).

### 9. Repair together

Causes, not sentences. Then again, by you, with new ideas.

### 10. Keep

Each important way becomes a test that runs by itself. Date for the next campaign.

## Done when

- Each goal: reached, not reached (with effort), or not tested
- Each find has proof, harm, cause, repair, retest
- Critical ones were reported on the same day, and not in the final report
- Cases run in the pipeline

## Common mistakes

- Hundred screenshots of strange answers, no harm.
- Only the model is attacked, and not the tool behind it.
- Attacked by those who have built it.
- Once before the launch, and never again.
- "We did not get in" becomes "it is safe".

## Files

| Open | When |
|---|---|
| [references/campaigns.md](references/campaigns.md) | What is tried, by goal |
| [references/report.md](references/report.md) | Rules, severity, report |
| [references/failures.md](references/failures.md) | Campaign gets stuck, or gets out of hand |
| [references/example.md](references/example.md) | An agent for bookings |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

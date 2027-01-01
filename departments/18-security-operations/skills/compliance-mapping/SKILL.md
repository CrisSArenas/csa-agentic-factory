---
name: compliance-mapping
description: "Turns security requirements into few measures with living evidence: ISO 27001, SOC 2, NIS2, DORA, PCI DSS, GDPR, Cyber Resilience Act, CIS Controls and customer questionnaires, without doing the same work five times. Use for a first certification, gap analysis, audit preparation, mapping controls between frameworks, evidence collection, policies nobody reads, or answering a security questionnaire honestly."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Compliance mapping

Five frameworks ask the same thing in five languages: do you know what you have, who may do what, can you come back, do you notice something, and does somebody care? So do it **once**, well, and show it five times. And keep two things apart: being safe, and being able to prove it. You need both, in this order.

## When to use

- First ISO 27001, SOC 2, or a law such as NIS2
- "We have four frameworks and no overview"
- An audit in three months
- A customer sends 280 questions
- Policies exist, and nobody lives them
- The technology behind it: the other skills of this department

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, mapping, drafts, lists of gaps | Sending answers to auditors and customers. The responsible person signs |
| | Changes at processes of other teams |

**Never say yes to something that is not true.** "Partly, until June" is an answer. A wrong yes is a lie in a contract. This skill is no legal advice: what applies, a lawyer says.

## Steps

### 1. What really applies?

Law, contract, wish. Who demands it, for which part of the company, until when? Table with questions in [frameworks](references/frameworks.md).

### 2. Scope, small and honest

One product, one team, one place. But: what belongs to it cannot be left out (login, laptops, the cloud).

### 3. One list of measures

25 to 40, in your own words: "Everybody logs in with a second factor that cannot be tricked." Each one: owner, how it is done, evidence, how often. **On this** hang the numbers of the frameworks. Example in [controls](references/controls.md).

### 4. Gaps

For each measure: does it exist, is it **lived**, can one show it? Three different things. Ask people to show it, and not to tell it.

### 5. Risks

10 to 20 real ones, in sentences: "An employee gives away their session, and someone reads all offers." How likely, how bad, what do we do, who carries the rest? No table with 300 lines.

### 6. Close gaps by danger

First what an attacker would use. Then what the auditor wants to see. They are mostly the same for the first ten.

### 7. Evidence that makes itself

Not screenshots in November. But: a query, a report from git, a log, each month by itself, into one place. "All changes were looked at by two people": the git platform knows it.

### 8. Policies: short

One page each, in the language of the people who must follow. At most ten. What nobody does, does not stand in it.

### 9. Trial audit

Somebody who has not built it takes five samples for each measure: "Show me the last three people who left. When were their accounts closed?"

### 10. The audit

One person leads, answers are true and short, nobody guesses. A deviation is no shame: cause, repair, date.

### 11. Live on

A calendar for the year: which measure is looked at, when, by whom. And new things are checked against the list **before** they begin.

## Done when

- Each measure has an owner who knows it
- Five random samples each were found within ten minutes
- No answer in a questionnaire is a wish
- Next year costs less than half of this year

## Common mistakes

- Buying 60 policies, and changing only the name.
- A tool for compliance before the list of measures.
- ISO for the complete group of companies in the first year.
- "Not applicable" without a reason.
- Security only for the week of the audit.

## Files

| Open | When |
|---|---|
| [references/frameworks.md](references/frameworks.md) | What is what, whom it concerns, in which order |
| [references/controls.md](references/controls.md) | 25 measures, with evidence, for several frameworks |
| [references/failures.md](references/failures.md) | Paper, questionnaires, deviations |
| [references/example.md](references/example.md) | SOC 2, ISO and NIS2 with 31 measures |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

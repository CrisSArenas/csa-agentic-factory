---
name: threat-model
description: "Finds what can go wrong in a system before somebody else does: what is worth protecting, a picture with trust borders, attackers with their real abilities, six questions at each border, protections shown in code, and a short list of risks with owner and test. Use before building or changing systems with accounts, data, files or money, before a security audit, after an incident, or when a team argues about what to secure first."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Threat model

Security work without a threat model is tidying up at random: one repairs what the last article was about. An hour with a picture shows what really counts **here**. The most valuable moment is mostly when somebody draws an arrow, and another one says: "Wait, that one goes past the login?" No document is needed for it that nobody reads. Needed are a picture, ten sentences, and names.

## When to use

- New system, or one that gets accounts, data, files, money
- New border: partner, app, public interface
- Before `security-audit` and a pentest: they begin with it
- After an incident
- Dispute about what comes first

AI features: `ai-threat-model`. One single change: `security-diff`.

## Safety first

Drawing and asking is free. The result shows where you are weak: few readers, not in a public repository. Nothing is tried out on live systems here.

## Steps

### 1. What is worth it?

Three headlines that must never appear. "Patient data on the net", "Bookings paid out twice", "A week of standstill". From those who carry the business.

### 2. Draw it

Together with the builders, 30 minutes, ten boxes. Who talks to whom, **what** flows, where it is stored. Also: administration, support, backups, pipeline, partners. [Drawing](references/draw.md).

### 3. Borders

A line where trust changes: internet -> server, user -> administrator, customer A -> customer B, own -> partner, program -> database.

### 4. Who?

Four or five real ones, with what they can do already: curious customer, former employee, fraudster with many accounts, somebody with a stolen laptop, criminals who take anybody. No secret services, if you sell bread.

### 5. Six questions at each border

Pretend to be somebody, change something, deny it, see too much, stop it, get more rights. [Questions](references/questions.md).

### 6. Sentences

"A former employee can still log in to the administration with the shared password, and export all customers." Who, how, harm.

### 7. What protects today?

With the place: file, setting. Cannot be found: does not exist. "We surely have that" is a no.

### 8. Sort

Harm x how easy. The first five to ten. The rest into a list.

### 9. Decide

Repair, make smaller, hand over (insurance, provider), accept. For each: owner, date, **test** with which one sees it.

### 10. Use it

Save as `THREAT-MODEL.md`, two pages. Orders for the audit come from it. Look again with each new border.

## Done when

- Builders and owner say: yes, that is our system
- Five to ten risks, each with protection or decision, owner, date, test
- Protections were looked up, and not claimed

## Common mistakes

- 80 risks out of a tool.
- Only hackers from outside. Not: support, backups, former people, mistakes.
- Picture of the plan, and not of reality.
- "Encryption" as the answer to everything. Against whom?
- Made once, for the certificate.

## Files

| Open | When |
|---|---|
| [references/draw.md](references/draw.md) | Picture, borders, what is forgotten |
| [references/questions.md](references/questions.md) | Six questions with examples and protections |
| [references/failures.md](references/failures.md) | Too large, no agreement, lies in the drawer |
| [references/example.md](references/example.md) | A booking system for doctors |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

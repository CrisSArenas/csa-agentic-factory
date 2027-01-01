# Example: one missing `await`

*Made up. The arithmetic is real.*

## 1. The original

Pentest: "A normal user can delete projects."

```ts
if (!canDelete(user, project)) return res.status(403).end();
await db.project.delete({ where: { id: project.id } });
```

`canDelete` had become `async` in March, because it now asks the database. Without `await` it is a promise. `!promise` is always false. So: everybody may. For two months, tests green, because they only tried the administrator.

Repair: `await`. One word. "Closed."

## 2. Cause

"A check that answers later is used as if it had answered." Parts: check gives back a promise / used in a condition / nobody waits.

## 3. Searches

| | Search | Hits | Real |
|---|---|---|---|
| 1 | `!canDelete(` | 4 | 2 (with the original) |
| 2 | All functions `can*`, `is*`, `has*` that are `async`, without `await` in front | 31 | 5 |
| 3 | Rule by types: promise in a condition | 12 | 6 |

Search 3 is no text search, but a rule that exists: `@typescript-eslint/no-misused-promises`, and beside it `no-floating-promises`. Both were switched off. In the settings since 2022: "too many errors".

Found by 3 and not by 2: `if (limits.check(user))`. No `can`, no `is`.

## 4. Widened: the belief

"If a check says no, it stops." Where else is the answer of a check not looked at?

```ts
validateInvoice(input);          // gives back { ok: false, errors }, and nobody looks
```

Search: functions `validate*`, `check*`, `verify*`, whose result is not used: 9 hits, 3 real. One of them: `verifySignature(body, header)` at the webhook of the payment service. So each stranger could report "paid".

This one is worse than the original. And has no `await` at all.

## 5. Count

6 + 3 = 9 with the original. Reachable by everybody: 2. By users: 5. Internal: 2.

Was the webhook used? Log: compared 14 months of "paid" with the payment service: all exist there. No.

## 6. Repair

- The webhook within the hour
- `await` at six places
- **So that it cannot happen**: checks no longer give back yes or no, but throw: `await requireDelete(user, project)`. Forgotten `await`: reported by `no-floating-promises`. Forgotten result: there is none anymore
- Rules on. 212 old hits: 9 real ones repaired, others with a base line, number may only fall. After 5 weeks: 0

## 7. Check of the check

Old version of March checked out, rule run: finds the original. And for the webhook? Not found by it. So a second rule: functions `verify*`, `validate*` must throw. Finds it.

## 8. Test

Test over all addresses that delete or change, with a normal user: expects 403. 88 addresses, 4 seconds. It would have found it in March.

## 9. Told

"If a check is `async` and you forget `await`, everybody gets in. Please use `require...()`, it throws." Two lines, in the channel. Template for new services changed as well: it contained the old form.

Three other repositories of the company: 4 more.

## What to notice

- The original was one word. The worst sibling looked completely different.
- The tool that would have prevented it was there, and switched off.
- The repair of the kind: a check that cannot be ignored.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

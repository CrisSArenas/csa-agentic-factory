---
name: prove-patch
description: "Proves that a security fix really closes the hole: a harmless test that fails before and passes after, the fix removed once to see the test fail again, attempts to get around it, normal use unharmed, the same flaw elsewhere, and a careful release. Use after any vulnerability fix, when a report says fixed, before closing a pentest finding, or when a fix looks like it only blocks one example."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Prove patch

"Fixed" mostly means: the example from the report no longer works. An attacker does not take the example. They take the next form, the other address, the older interface. So a repair is proven only when three things are shown: the test was **red** without it, it is **green** with it, and somebody who wanted to get around it did not get through. And all of this harmlessly, and quietly, until the users have the new version.

## When to use

- Each repair of a security hole
- Report of a pentest says "please check again"
- Repair looks like "if the text contains `../`, refuse"
- Before closing a find

Searching for more of the same: `variant-hunt`. Judging a change in general: `security-diff`. Confirming that it was a hole at all: `verify-finding`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Tests in your own environment, harmless marks | Trials at production |
| | Publishing details, before the repaired version is out |

The proof does no harm: reads an invented record, writes `BLUEBIRD`, asks an own address. The one who repaired does not confirm alone.

## Steps

### 1. Understand the cause

One sentence, without names of files: "The id comes from the request, and nobody asks who owns the record." Otherwise one repairs a symptom.

### 2. Test at the real entrance

Through the same way as the attacker: request with an account, and not the inner function. [Tests](references/tests.md).

### 3. Old version: red

Output kept. If it is green, the test is wrong, or the hole was something else.

### 4. Repaired version: green

### 5. Take the repair out: red again

Exactly these lines back. Shows that it is **this** change that helps, and not chance, other data, another version. Then in again.

### 6. Get around it

Ten attempts: other way, other form, other user, two at once, older interface. [Ways around](references/around.md).

### 7. Is it at the right place?

Does it sit where **all** ways pass, or at one door? Is it a list of bad things? Then it will be passed.

### 8. Normal use

All tests. Plus the cases next to it: names with `'`, files with spaces, administrators, old customers.

### 9. The same elsewhere

`variant-hunt`. In older versions that are still cared for, too.

### 10. Was it used?

Logs since the hole exists. And what remains after the repair: stolen keys, changed data, sessions?

### 11. Release

Quickly, and the text of the commit neutral. Details after the users could update. [Release](references/release.md).

## Done when

- Red, green, red, green: four outputs are there
- Attempts to get around are listed, none goes through
- Somebody other than the builder has confirmed
- The test stays in the collection

## Common mistakes

- Test checks that the function exists, and not that strangers get nothing.
- Repair in the surface.
- Only tested with the example from the report.
- Commit "Fix critical hole in password reset", three days before the release.
- Hole closed, stolen sessions still valid.

## Files

| Open | When |
|---|---|
| [references/tests.md](references/tests.md) | Harmless tests by kind of hole |
| [references/around.md](references/around.md) | Attempts to get around it |
| [references/release.md](references/release.md) | Order, telling people, older versions |
| [references/failures.md](references/failures.md) | Test does not become red, repair breaks things |
| [references/example.md](references/example.md) | Downloading invoices of others |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

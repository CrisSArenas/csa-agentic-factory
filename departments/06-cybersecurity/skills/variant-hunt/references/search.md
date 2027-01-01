# Searching

From coarse to fine. Each step finds the original, otherwise back.

## 1. Text

```
rg -n "findUnique\(\{ where: \{ id" src
rg -nU "findUnique\(\{\s*where: \{ id[^}]*\}\s*\}\)" src     # over several lines
git log -S"findUnique({ where: { id" --oneline               # who has written this, where else?
```

Quick, everywhere, also in settings, scripts, templates, documentation.

## 2. Structure

Finds the form, no matter how it is written.

```yaml
# semgrep
rules:
  - id: load-by-id-without-owner
    languages: [typescript]
    severity: ERROR
    message: Load records with their owner. Use loadOwned().
    patterns:
      - pattern: $DB.$TABLE.findUnique({ where: { id: $ID }, ... })
      - metavariable-regex: { metavariable: $TABLE, regex: ^(offer|invoice|order|contract)$ }
    paths: { exclude: ["src/system/**"] }
```

```
semgrep --config rule.yaml src
```

`ast-grep` is similar: `ast-grep -p '$DB.$T.findUnique({ where: { id: $ID } })'`.

## 3. Flow

"From the request to here, without passing a check." CodeQL, Semgrep with data flow, or by hand from the entrance. Slow, exact. Worth it for serious causes and large code. Look at the license conditions of the tools for closed code.

## 4. Run

Some things are found more easily from outside: a test that goes over **all** addresses with a foreign user, and expects 404. Finds what no search of text would: generated routes, libraries.

```python
@pytest.mark.parametrize("route", [r for r in app.routes if "{id}" in r.path])
def test_stranger_gets_nothing(route, stranger, record_of_ana): ...
```

## Widening

| Step | Search | Hits | Real | Noise | On? |
|---|---|---|---|---|---|
| 1 | exactly this call | 1 | 1 | 0 | Yes |
| 2 | all tables | 23 | 6 | 17 | Yes |
| 3 | `findFirst`, `update`, `delete` too | 61 | 9 | 52 | Yes |
| 4 | raw SQL with `WHERE id` | 14 | 2 | 12 | Yes |
| 5 | every query without `customer_id` | 410 | 9 | 401 | **Stop** |

## Who, and when?

`git blame` of the original: same week, same person, same template? Not for blame. In this time, look at other files.

## Let an agent help

It gets the sentence of the cause, the original as an example, a list of files. One portion each, answer as a table with `file:line`, reason. Counter-check: put in the old version of the original. Does it find it? If not, its "nothing found" is worth nothing.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

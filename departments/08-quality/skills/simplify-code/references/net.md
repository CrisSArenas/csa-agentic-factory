# Pinning the behavior before you cut

## Why

"Same behavior" is a claim. You can only check it if you have recorded the old behavior. Existing tests often check only the good way, and the strange cases live in the code you find ugly.

## Recording tests

Write a test that says what happens **today**, and not what would be right:

```python
CASES = [
    ("", None),
    ("  12 ", 12),
    ("12,5", 12),       # cuts off. Strange, but today it is like this
    ("-3", -3),
    ("abc", None),
]

def test_parse_amount_as_today():
    for text, expected in CASES:
        assert parse_amount(text) == expected, text
```

How to find the cases: read each branch, and choose an input for each. Add: empty, very long, wrong type, twice.

If you find something wrong here, write it down as its own task. Do not repair it now. Perhaps somebody relies on it.

## Old against new

For functions that calculate or transform something, keep the old version for a short time beside the new one:

```python
import random
from old_rules import fee as old_fee
from rules import fee as new_fee

def test_same_as_before():
    rnd = random.Random(7)                      # same numbers each time
    for _ in range(10_000):
        amount = rnd.randrange(0, 1_000_000)
        days = rnd.randrange(-5, 400)
        assert old_fee(amount, days) == new_fee(amount, days), (amount, days)
```

Then delete the old version and this test. Keep the cases that were interesting.

## For larger things

| Thing | Compare |
|---|---|
| Interface | Status, headers and body for a list of recorded requests |
| Page | Screenshots of the same states, and the keyboard order |
| Report or file | The complete file, line by line |
| Job | Rows before and after, on a copy of the data |
| Database access | Number of queries, and the rows |

Take real cases only without personal data. Times, random numbers and identifiers change each time: replace them before comparing.

## Who uses it?

Before something is deleted:

1. Search for the name in the whole project, also in templates, settings, pipelines and docs.
2. Search for parts of the name. Names are sometimes put together: `"export_" + kind`.
3. Is it part of a package or an interface for others? Then outside users exist, until somebody proves the opposite.
4. Is it started by a timer, a message or by hand? Ask the people who run it.
5. Not sure? Add a log line, and wait for one full cycle. For a yearly report, that is a year.

## When the net is thick enough

Break the code on purpose in the place you want to touch. Does a test turn red? Then begin. If everything stays green, the net has a hole exactly there.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

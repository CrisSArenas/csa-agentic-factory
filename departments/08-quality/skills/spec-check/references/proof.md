# Which proof fits which promise

## By kind of promise

| Kind | Good proof | Not enough |
|---|---|---|
| Something works | Done it as a user, from start to end | The function exists |
| A limit | Just below, exactly at, and just above the limit | One small value |
| Something is refused | Tried it, and checked that nothing was saved | The button is hidden |
| A time | Measured several times with realistic data | "Feels fast" |
| A right | Tried with a second user who must not | Tried as an admin |
| A message | Seen on the screen, in each language | The text stands in the file |
| A job at night | The log of a real run, and the result | The schedule is set |
| A mail | Received in a test mailbox | The send function was called |
| "As before" | Same input to old and new, results compared | The old tests are green |
| Never | Searched for ways around it, and named them | Did not see it happen |

## Reading a test as proof

A test counts only if all three are true:

1. It goes the same way as the user, or close to it.
2. Its expected value comes from the spec, and not from the program.
3. It fails when the promise is broken. Try it: break the line, run the test, and put the line back.

The name does not count. `test_upload_limit` can upload a file of 1 KB and be happy.

## Trying it yourself

Write down what you did so that somebody else can repeat it:

```
P3  Files above 20 MB are refused
Did:      uploaded 20.0 MB, 20.1 MB and 200 MB as user "test2"
Saw:      accepted / "File is too large (20 MB at most)" / connection closed, no message
Result:   partly. Above 100 MB the web server cuts off before our message comes
```

The third value made the difference. Limits often exist in several layers, and the lowest one wins.

## When you cannot tell

| Reason | What you need |
|---|---|
| No access | Name the system and the right. Do not ask for a password |
| No data | Invented data with the same shape and size |
| Needs months | Choose an earlier sign, and a date to look again |
| Another team | Their proof, with date and name |
| Never measured | One measuring command. See `performance` |

"Cannot tell" is an honest result. "Probably met" is not a result.

## How old may proof be?

Proof belongs to one version. After a change in the same area, it has to be repeated. For a release, repeat the five most important promises on exactly what will be released, and not on the branch from last week.

## How much?

Let the harm decide:

- **Money, rights, deletion, law:** try it yourself, and have a test
- **Main way of the user:** try it yourself
- **The rest:** a test that you have read
- **Pure looks:** one look

If you run out of time, write what was left out. Ten promises with real proof and ten with "not checked" are worth more than twenty with "looks fine".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

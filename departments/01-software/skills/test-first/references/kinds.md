# Which test for what?

| Kind | For | How many | Speed |
|---|---|---|---|
| Logic alone | Rules, calculations, states | Most | ms |
| With the real database | Queries, rights by line, migrations, two at once | Some for each query | 10 to 100 ms |
| One service from outside | Entrance: form, errors, who may | One to three for each way | 100 ms |
| Agreement between two | Both sides against the same examples | One for each seam | |
| Complete way in the browser | The five ways that earn money | 5 to 15 | Seconds |
| Rule with random values | "Apart and together gives the same", "sum never negative" | Few, strong | |

Rule: test at the **lowest** place at which the fault can be seen. A wrong tax belongs to logic, and not into the browser.

## What do I replace?

| Replace | Do not replace |
|---|---|
| Services of others: payment, mail, AI | Your own logic |
| Clock, chance | The database, if it is about queries |
| Slow and dear things | Simple helpers |

Better a small working replacement (`FakeMailer` with a list of sent mails) than a mock that knows each call. And for services of others: real recorded answers, also the ugly ones. Once a day a test against their test system: has the form changed?

The clock: give it in (`today`). Then no test fails on 31 December.

## Old code without tests

1. What does it do **today**? Not what it should do
2. Take 20 real inputs, run them, store the results. That is the test (characterization)
3. Also the strange ones. Perhaps somebody relies on them
4. Is it impossible to call? Smallest cut: take the logic out as a function, by machine, without a change
5. Now change something

## Names

`refuses an expired coupon` instead of `test_coupon_3`. When it is red, the name is the message. All names one after the other are the description of the function.

## Shape of a test

Prepare, act, check. One action. One reason for failing. Data in the test itself, only what matters:

```ts
const order = anOrder({ country: "CH" });      // everything else is a sensible default
```

Then one sees: it is about the country.

## How much?

Percent of covered lines shows what is **not** tested. It does not show that something is tested well: a line can be run, without anybody looking at the result. Goal: each rule, each edge, each fault that has happened. Whether the tests are good is shown by mutations (`test-audit`).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

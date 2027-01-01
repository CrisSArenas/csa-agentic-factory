# Breaking on purpose

## By hand

For one audit, 20 to 40 well-chosen changes are enough. Each one imitates a mistake that people really make.

| Change | Imitates |
|---|---|
| `>` becomes `>=` | Wrong limit |
| Delete one check of rights | Forgotten check at a new address |
| Delete the filter for the customer | Data of others is visible |
| Return an empty list | Silent failure |
| Swallow the error | "It does not crash any more" |
| Swap two parameters of the same type | Quantity and price confused |
| Leave out the second write | Half-finished change |
| Call the same thing twice | Repeated message |
| Shift a date by one day | Time zone |
| Leave out the rounding | Cents do not add up |

## The course

```
git switch -c audit/break-tests
# change one line
npm test            # or the command of the project
git diff            # write down the change and the result
git restore .       # put it back, before the next one
```

Always only one change at a time. At the end, `git status` has to be clean, and the branch is deleted.

Write a table:

| # | Worst thing | Place | Change | Tests | Result |
|---|---|---|---|---|---|
| 1 | Others' invoices | `invoices.py:44` | Filter deleted | all green | **hole** |
| 2 | Wrong total | `total.py:18` | Rounding left out | 3 red | protected |

## With a tool

There are tools that make hundreds of such changes on their own. This is called mutation testing. Well-known ones: Stryker for JavaScript, TypeScript, C# and Scala, PIT for Java, `mutmut` for Python. They report the share of changes that were noticed.

How to use them well:

- Only for the core: money, rights, rules. For the whole project it takes hours
- First make the tests quick and reliable, otherwise the results are random
- Read the survivors, one by one. Some change nothing that can be seen, such as a text in the log. This is fine
- Do not turn the percentage into a goal for people

New packages need the yes of the owner. Without one, work by hand.

*Checked on 2027-01-01: [Stryker](https://stryker-mutator.io/), [PIT](https://pitest.org/), [mutmut](https://mutmut.readthedocs.io/).*

## Is red really red?

Read the message. Three kinds of red:

1. **Right:** "expected 403, got 200". The alarm names the problem.
2. **By accident:** a picture of the whole page differs. Somebody will simply update it.
3. **For another reason:** the program did not start any more, because your change had a typing error. This does not count.

## Breaking around the code

The code is not the only thing that can break. Ask also: would anything turn red if

- a migration were missing,
- a setting had the wrong value in production,
- the outside service answered with a new field or with an error,
- a job did not run at all?

Here tests are often the wrong tool. Then a check at the start or an alarm belongs there, see `observability`. Write down which net is responsible for which kind of mistake.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

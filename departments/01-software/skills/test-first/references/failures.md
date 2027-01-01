# Tests that do not help

## A. Never red

| Cause | |
|---|---|
| No check in it, or `expect(x)` without an end | Lint rule |
| `await` forgotten: the test is over before something happens | Lint rule |
| The same formula on both sides | `expect(total(a,b)).toBe(a*b*1.19)`. Write 119 |
| Everything replaced | Delete the function: still green? |
| Checks that "something" came | `toBeTruthy` on an error object is also true |
| Skipped, since March | List of skipped ones with a date |

## B. Red for no reason

Time, chance, order, network, animation, shared data. Each one has a repair: clock given in, fixed number for chance, own data for each test, no real network, wait for something visible and not for two seconds. `debugging`, failures, flaky tests.

## C. Each change breaks 30 tests

They know too much of the inside: called functions, order of calls, private fields, complete HTML. Test through the entrance that others use too. If tidying up (without new behavior) breaks tests, the tests are wrong.

## D. Too slow

Above about a minute, nobody runs them. Slowest ten (`--durations=10`). Mostly: starting the database for each test (once, and take changes back), real waiting, too many browser tests. Split: quick ones with each saving, all of them in the pipeline, side by side.

## E. Nobody understands them

200 lines of preparing in a file far away. `user3` with 14 fields. What is it about? Small builders with defaults, the important thing in the test.

## F. They were made to fit

Code is there, the test copies what it does. It also confirms the fault: "expected 110", because 110 came out. So: expected value **before**, by hand, from the spec or the person who knows.

## G. An agent writes tests

Typical: many, similar, all green, about simple things. Ask for: list of behaviors first. Then each one seen red. Then mutations: which line may be turned without anything noticing it? And look whether old tests were made softer.

## H. Tests as a brake

Everything is tested, also getters, and the framework. Delete tests that have never found anything and cannot find anything. A test costs reading, time, care.

## I. Green tests, broken product

Parts are tested, and the seam is not. One complete way through everything is missing. Or: test data are too clean. Take real ones, without names: apostrophe, two first names, country without a postcode.

## J. Test data of real people

Not allowed, and not needed. Invent them, or make them unrecognizable: `data-privacy`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# When building goes wrong

## A. The change grows

Ordered was a field, now there are 14 files.

| Reason | Do |
|---|---|
| The ground does not fit | Stop. First a small change that prepares it, own commit. Then yours is small |
| "While I am here" | Out again, onto the board |
| It was larger than thought | Back to `make-plan`, tell the owner |

## B. It does not fit to the project

Works, and looks foreign: other names, other errors, other library for the same thing. You have not looked for the similar thing. Find it, and make yours like it, also if you would prefer another way.

## C. Almost ready, for two days

The easy 80% are there. What remains is the unknown. Say it: "Reading works. Writing fails because of X. I do not know if it is possible." Trial of two hours, then decide.

## D. A function that does not exist

Especially with generated code: a method of the library that would be nice. Look into its **types** or its documentation for your version. Not into your memory.

## E. Green, and wrong

Tests replace exactly the part that is broken. Try it by hand, with the real thing in test. Or the tests were adapted to the result: look at their difference first.

## F. It works, and nobody knows why

After six tries it runs. Take away one try after the other. What is really needed? Otherwise, five superstitions stay in the code.

## G. Broke something else

Who else calls this function? `grep`, types, tests of the others. If a shared function gets a new parameter with a default: did somebody rely on the old behavior?

## H. The reviewer says "too much"

They are right. Not explain, but cut: preparing, moving, new. Three changes of 100 lines are read today. One of 900 next week, badly.

## I. Interrupted in the middle

Nothing half in the main branch. Smallest safe point, and `handoff`.

## J. The task is wrong

While building, you notice: this does not help the user. Say it **now**, with an example. Not after finishing. And don't silently build something else.

## K. Packages

It was "only a small one". It brings 40 others, its maker has not answered since 2022, its license does not fit. `dependency-risk`, before it comes in. Getting it out again takes days.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

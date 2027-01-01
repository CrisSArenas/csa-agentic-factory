# When tidying up goes wrong

## A. Red, and nobody knows why

Steps too large. Back to the last green. Do half of it. If that is red too: half again. After ten minutes of searching, always back.

## B. Tests must be changed

Then either the behavior has changed (stop!), or the tests know too much of the inside. For the second: first change the tests so that they go through the entrance, **with the old code**, green. Then go on.

## C. It gets larger and larger

One thing pulls the next. Mikado: write down what would be needed first, take everything **back**, begin with the smallest leaf. Small piece, save. Then the next one.

## D. The branch lives for weeks

Everybody else goes on, and each morning there are conflicts. Bring it in, in parts, also if the old way still exists beside it. Cannot be done in parts? Look at step 6 of the skill: old entrance, new inside.

## E. Afterwards it is more complicated

Five small files instead of one, and one must open all of them. Interfaces with one implementation. "More flexible." Ask somebody who does not know it to find a certain thing, in both. Who is quicker? Throw away what does not help.

## F. The "fault" was needed

`// +1 day, no idea why`. Repaired. Three weeks later, accounting calls. So strange things: write down, ask, own change with a test that says **why**.

## G. Slower

Nicely cut into small functions, and each one asks the database. Measure before and after. Count the questions.

## H. Two ways, forever

70% are moved. Then something else was more important. Now everybody must know both. Finish it, before the next one is begun. A number in the pipeline helps to not forget it.

## I. Somebody was broken who stands outside

Names in JSON, in logs, in metrics, in addresses, in translations, environment variables, jobs that read a file. "Only renamed." Search for the name as **text** in all repositories, dashboards, alarms. Public things in three phases: `api-design`, changes.

## J. Without a reason

Somebody did not like the style. Two days, and nobody gets anything from it. Except for conflicts. The question from step 1 protects against it: **which** next change?

## K. Generated "improvement"

An agent was told: "Clean up this file." 600 changed lines, other names, other errors, a case is missing. Give it: one kind of step, one file, tests green without a change, difference below 100 lines. And then the next.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

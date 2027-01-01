# Rules for agents and people

`AGENTS.md` is read in **each** session. So each line costs attention, every day. 30 good lines are followed. 300 lines are skimmed.

## A good rule

| | |
|---|---|
| Says what to do | "Dates with `formatDate()`" and not "be careful with dates" |
| Has a reason | "..., because partners read DD.MM.YYYY". With it, one can decide in new cases |
| Concerns something that happened | And would happen again |
| Cannot be done by a machine | Otherwise it is a lint rule |
| Is short | One to two lines |

## What does not belong in

- What one sees in the code: folders, names of the libraries
- General wisdom: "write clean code", "think carefully"
- What the linter does
- Long explanations. A link to the page, for the moment when it is needed
- Rules that contradict each other
- SHOUTING. If everything is important, nothing is

## Where does it belong?

| Concerns | Place |
|---|---|
| Always, everybody | `AGENTS.md` at the top |
| One folder | `AGENTS.md` in this folder |
| A kind of work (release, migration) | A skill. It is read only when needed |
| One place in the code | A comment there |
| One project for two weeks | Board |

## Does it work?

Try it: give an agent a task at which it used to make the mistake, in a fresh session. Three times **without** the rule, three times **with** it.

| Without | With | |
|---|---|---|
| 3 wrong | 0 wrong | Keep |
| 3 wrong | 2 wrong | Write it anew, or a machine check |
| 0 wrong | 0 wrong | Not needed. Out |

The third case is frequent: newer models do by themselves what one had to tell the older ones.

## Cleaning up, each quarter

For each line: when did it help last? Is the reason still true? Is there a check for it by now? Out with it, in doubt. If the mistake comes back, it comes in again, better written.

A good sign: the file has become shorter, and there are fewer mistakes.

## Examples

| Before | After |
|---|---|
| "IMPORTANT: NEVER forget to run the tests!!!" | (out: the pipeline does it) |
| "Use good variable names" | (out) |
| "Be careful with the orders table" | "Read orders through `orders_valid`. The table also contains test orders" |
| "Always ask before doing anything" | "Ask before: new packages, migrations, mails to customers" |
| Explanation of the release on 60 lines | "Release: skill `ship`" |

## From a talk to a rule

Somebody corrects you: "Not like this, we always do X." Before it becomes a rule, ask: is it always so, or today? Why? Is there a place in the code that shows the opposite? Then write it, show it to this person, and try it once. Half of all corrections are about today, and do not belong into a file that everybody reads forever.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

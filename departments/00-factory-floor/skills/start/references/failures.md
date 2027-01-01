# Wrong doors

## A. Too much process

| Sign | Repair |
|---|---|
| A spec with two pages for a text on a button | Change it, show it |
| Four agents for one file | One |
| The owner asks: "Is it still not done?" | You are planning what could be done already |
| More text about the work than work | Stop, take the next smallest real step |

Cause: fear. Ask: "What is the worst that happens if I simply do it?" If the answer is "we undo it", do it.

## B. Too little

| Sign | Repair |
|---|---|
| "Only a small change", and a migration of the database is in it | It cannot be undone: two reviews, and a yes |
| The third misunderstanding with the owner | `interview`, now |
| Tests are green, and nobody knows what was promised | `spec`, also afterwards |
| A login, a payment, a right is touched | Never small |

Cause: hurry, or one word: "only", "just", "quickly".

## C. Wrong subject

- "The page is slow" opens `frontend`, and it is the database. So first measure: `performance`, and then the subject.
- "Kubernetes is broken", and it is the program. The skill for the platform has a first step that shows it. Follow it, and go on.
- "We need an agent", and it is a form with three fields.

The word in the request names the **place where it hurts**. Not the cause.

## D. Several skills at once

Five pages open, and each one says "first ...". Take the one for the **first** step. Close it, then the next one.

## E. The request hides a decision

"Move everything to Postgres" is a solution. Which problem? Ask for it once: "What gets better for you then?" Often the answer leads to another door. Or it confirms this one, and then the work is better.

## F. The path was right, and is no longer

| Happened | Go to |
|---|---|
| While repairing, you find that the design is wrong | Say it. Finish the small repair, and the design becomes an own task |
| While building, you find a hole | Stop, tell it, `security-diff` |
| The plan is wrong in step 2 | `make-plan` again. Don't force it |
| After three tries the same fault | Stop. Say what you need |

## G. Nobody said the path

You work for an hour, and the owner had thought of something else. One line at the beginning prevents this. It costs ten seconds.

## H. Words that should make you careful

| Word | Look at |
|---|---|
| "only", "just", "quickly" | What hangs on it? Data, rights, money? |
| "all", "every", "clean up" | How many is that? Show the list first |
| "as always" | For whom? Since when? |
| "temporary" | Until which date, and who takes it away? |
| "like production" | With real data of people? |
| "nobody uses this" | Look at the log |

None of them forbids anything. Each one costs one question or one look.

## I. The short form, when there is no time

1. What is wanted, in one sentence?
2. Can it be undone?
3. Which one skill?
4. How do I see that it is good?

Four answers, one minute. If one is missing, that is the first step.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

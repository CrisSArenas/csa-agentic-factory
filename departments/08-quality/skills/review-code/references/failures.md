# When the review gets difficult

## The change is too large

You notice it when you start to skim. Then your approval is worth nothing.

1. Ask for parts: first moves and renames without new behavior, then the preparation, then the new behavior.
2. If that is not possible, read in this order: data and migrations, entrances, core logic, callers, tests, the rest.
3. Take breaks between the parts, and keep a list of files with "read" or "not read".
4. Say in the verdict what you did not read. A verdict for half of the change is a verdict for half.

Generated files and lock files: do not read each line, but check that the generator creates exactly the same result, and which package names are new.

## There is no goal

Write: "I think this should do the following: ..." Ask the author to confirm it before you go into detail. If nobody can say what the change is for, this is the result of the review.

## The author does not agree

Find out what kind of dispute it is.

| Kind | Way out |
|---|---|
| About a fact | Show a failing test. This ends nearly every dispute |
| About a risk | Name the harm and how often. The owner of the product decides |
| About taste | The author wins |
| About the style of the project | The existing code wins. If there are two styles, write the decision down once |

After two rounds in writing, talk. Then write the result into the review, so that others can follow it.

## "We have to release today"

Time pressure changes what you look at, and not what you say. Check in this order: can it destroy data, can it open a door, can we go back? If all three are fine, name the rest as open points and let the owner decide in writing. Never write "ready" when you mean "not read".

## You do not understand the area

Say so at the top. Check what you can: failure, tests, limits, the way back. Name the person or agent who knows the area. A question such as "what happens with the old orders?" often helps more than the answer of an expert.

## Tests are red

Stop the review, unless you are asked to help. Red on the main branch too? Then write it down as its own problem, and compare: are there **new** red tests? "These always fail" must have a task and an owner. See `test-audit`.

## It works on the branch, but not after merging

Two changes can each be correct and break together. For risky changes, bring the branch up to date with main, run the checks again, and only then merge.

## You approved something that broke

Write down which question would have found it, and add it to the [questions](questions.md) of the project. Ask why no test and no check saw it. The review is one of several nets, and never the only one.

## Two reviewers say different things

Do not build an average. Put both findings side by side, with proof. One proven "must fix" outweighs five approvals. If they only disagree on how important it is, take the higher level until the owner decides.

## The reviewer is also the builder

This happens in one-person projects. Help yourself: leave time in between, read the change in another view, start from the last file, and let a fresh agent review without your explanation. Write openly that there was no independent person.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Turning sentences into promises

## The rule

A promise is one sentence that two people would judge in the same way. Test it: "How would I show that this is false?" If you have no answer, the sentence is still a wish.

## Splitting

> "Users can quickly upload large files, and get a useful message if something goes wrong."

There are at least five promises in here, and three of them are not decided:

| # | Promise | State |
|---|---|---|
| 1 | A signed-in user can upload a file | clear |
| 2 | Files up to ? MB are accepted | number missing |
| 3 | Files above the limit are refused | follows from 2 |
| 4 | "Quickly" means: ? seconds for ? MB | number missing |
| 5 | After an error, the message says what happened and what to do | clear enough, if you agree on the cases |

Ask for the numbers. If nobody answers, write down your assumption and mark it as one. Do not decide it in silence.

## Words that hide something

| Word | Ask |
|---|---|
| all, every, always | Really? Also old data, also guests, also on the phone? |
| only | Who checks this, and where? |
| fast, simple, secure | Compared with what? Which number? |
| as before | What did it do before? Who knows all of it? |
| etc., and so on | The complete list, please |
| should | Must it, or would it be nice? |
| automatically | When, how often, and what if it fails? |
| supports | Reads, writes, or both? |

## Promises that are not written down

Some things are expected without a word. Name them once at the start, and let the owner agree:

- Existing functions still work
- Old data can still be opened
- Others cannot see my data
- The page works with the keyboard and on a phone
- The same languages as the rest of the product

Do not invent a second spec here. Five lines are enough. Mark them with "expected", so that everybody sees where they come from.

## What must not happen

For each important "can", look for the "cannot" that belongs to it:

| Can | Cannot |
|---|---|
| A customer sees their invoices | ... and never those of another customer |
| An admin deletes a user | ... and never the last admin |
| The job sends a reminder | ... and never two on the same day |

These are the promises with the largest harm, and the ones which the usual tests leave out.

## Numbering

Keep the numbers stable. If a promise goes away, its number stays empty. Then `P7` in a task, a test and a report always means the same. Put the number into the name of the test if the project allows it: `test_p7_other_customer_gets_404`.

## How many?

A ticket: 3 to 10. A feature: 10 to 40. If you have more than 60, group them by part of the product and check the parts one after another. If you have only one, it is probably not split yet.

## A short check before you go on

- Is every sentence of the spec covered by at least one number, or marked as explanation?
- Are limits and error cases among them?
- Did the owner see the assumptions?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

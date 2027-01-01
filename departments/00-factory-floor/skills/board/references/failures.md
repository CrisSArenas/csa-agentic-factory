# When the board lies

## A. "Done", and it is not

| Cause | Repair |
|---|---|
| The check tests something else | Would it have been red before? Try it on the old state |
| Check is `echo ok`, or empty | Nobody may finish with that. Write a real one |
| It was good, and a later task has broken it | After joining: all checks again |
| Somebody has written "done" into the file by hand | The log shows it: no check ran |

## B. Claimed, and nobody works on it

The session has ended, without a word. After `claim_minutes` it can be taken. Before that, look into its copy (`.factory/worktrees`) and its branch: perhaps 80% is there. A note, then take it over.

## C. Nothing is ready

All wait for one stuck task. Look at the chain: what does T-02 really need? Often only the **form** of the answer, and not the finished thing. Then agree on the form, and remove the need.

## D. Everything is stuck

Read the reasons side by side. Mostly it is one: a right, a key, an answer. Ask the owner once, for all: "These four wait for one thing: ..."

## E. Too full

60 old tasks. Nobody sees the five that matter. Go through: in the last 30 days not touched, and nobody misses it? Drop, "no longer needed". Or into the collection of ideas. Whoever wants it back can add it.

## F. Nobody uses it

- Too much work: three fields are enough at the beginning, title, owner, check.
- There is a second list. One of both must go, today.
- The owner asks in the chat "how far are we?". Answer with the board, always. After a week, they look by themselves.

## G. Two have the same task

Both began without claiming. `next` and `claim` lock for a moment, so that this cannot happen. So: no work without a claim. What now? Compare both, take the better one, and say nothing bad.

## H. Tasks grow

"T-07: login" has lasted for three days, and there are nine notes on it. It was five tasks. Finish what is there with a smaller title, and put the rest on as new ones.

## I. Conflicts in git

The board lies in the project, and two branches have changed it. The files are small, one for each task, so it happens seldom. If it does: both states next to each other, the later event counts. Shared in a team over several computers? Then one place decides: a common branch for the board, or the tickets of your platform, and the factory only for what runs here.

## J. Something in it that should not be

A password in a note. Change it, now. Taking the line out is not enough: it is in the history. `secret-sweep`.

## K. A check hangs

It waits for an input, or a server never ends. The tool has a time limit (`round_minutes`). Make the check so that it ends by itself: `npm test -- --run`, and not the mode that watches.

## L. The board is right, and nobody believes it

Once the board was wrong, and since then everybody asks in the chat. Clean it completely, on one morning, with everybody. Then answer only with the board for a week.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

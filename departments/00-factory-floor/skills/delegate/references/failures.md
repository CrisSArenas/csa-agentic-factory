# What comes back

## A. "All done", and it is not

Most frequent. Look for: a test that was skipped or deleted, an error that was caught and hidden, a placeholder that was left in, a check that was made weaker, values that fit only to the example. So: always look at the difference, also at the **tests**. `factory gate --base main` finds deleted and skipped tests by itself.

## B. Right, and not what was asked

Two features more, half of the file made "nicer". In the brief was missing: change only these files, not included. Take back what was not ordered. Good ideas onto the board.

## C. Vague

"There could be a problem with the performance in some places." Which, how seen, how much? Demand in the brief: for each find place, proof, effect. Once more with this form. Or drop it.

## D. Invented

Functions, files, numbers that do not exist. Open two samples. If one is wrong: check **all**, or start anew. And in the brief: "For each statement the place. What you have not seen, mark as a guess."

## E. Yes-saying

You had written your opinion into it, and it came back in nicer words. Once more, by another one, without your opinion. Or ask for the opposite: "What speaks against it?"

## F. It asks a question and waits

Good sign, if it comes early. Answer it, and put the answer into the brief for the next time. If it comes after an hour: "in doubt" was missing.

## G. Too much text

Four pages. The important thing stands in the third. "Return: at most 20 lines, result first."

## H. It did something that it was not allowed to

Changed a file elsewhere, sent something, started a server. Stop. Look at what exactly happened, take it back if possible, tell the owner. Then: rights instead of requests. An agent that shall only read gets **no** tool for writing. See `permission-audit`.

## I. Stuck

It tries the same for the third time. After three failures with one cause: stop, `stuck` with the reason. What is missing: information, a right, or is the task impossible? The answer is mostly in its last output. Read it.

## J. It works alone, and not together

It tested in its own copy, with an older state. Join and run **all** checks again.

## K. Delegating took longer

Brief 15 minutes, reading 10, correcting 20, for a change of 12 lines. Write this down. A rule of thumb: below 30 minutes of own work, do it yourself, except when you need a fresh view.

## L. The same helper again and again wrong

Not the helper, but the kind of task. Write down which kind goes well (clear check, few files) and which does not (taste, much hidden knowledge). Give away the first kind.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

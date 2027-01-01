---
name: debugging
description: "Finds the real cause of a bug with a step-by-step method. Use when something is broken, a test fails or the behavior is not what you expect."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Debugging

## When to use

- Something used to work, or should work, and does not.
- You are tempted to "just try something".

## Steps

1. **See it.** Write one command that shows the bug. Run it. It must fail.
2. **Shrink it.** Remove data, settings and steps until only the bug is left.
3. **Ask what changed.** If it worked before, use `git bisect` to find the change.
4. **Guess on paper.** Write 2 to 4 possible causes, and what each one predicts.
5. **Test the guesses.** One at a time, cheapest first. Write down the result.
6. **Fix the source.** Go back to where the wrong value starts.
7. **Lock it.** Add a test that fails without the fix.
8. **Look around.** Search for the same mistake elsewhere.

## When you are stuck

- Check the boring things: right file, right version, right environment, saved, restarted.
- Read the error again, from the first line.
- Explain the problem to a fresh agent, without your theory.
- After three failed fixes, stop. Your picture of the system is wrong. Draw it again.

## Done when

- You can explain the bug in one sentence, and turn it on and off.
- The new test fails without the fix and passes with it.

## Common mistakes

- Changing code before the bug can be repeated.
- Catching the error so it is no longer visible.
- Believing that it "fixed itself".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

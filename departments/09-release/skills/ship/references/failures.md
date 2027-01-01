# When shipping gets stuck

## Conflicts with the main branch

Bring the main branch into yours, and solve each place by **understanding both sides**: what did the others want? Never take "all mine". Then run all the checks again, because a solved conflict is new code which nobody has reviewed. Tell the reviewer which files it was.

## The checks are red, and "it's not because of us"

Check it: is the main branch red too? If yes, repair it there first. If it is a random test, see `test-audit`. Do not skip, and do not merge with special rights, except with a written yes of the owner for this one time.

## Nobody reviews

Ask one person by name, with the size and the reason: "90 lines, ten minutes, blocks the payment topic." Make it smaller. After a day, ask the owner. Waiting does not replace a review.

## The owner does not answer

Then it is not released. Prepare everything so that one word is enough, and go on with something else. Silence is no yes, and neither is "sounds good" to a different question.

## Half released

Some servers are new, some old, or the database is new and the code is old.

1. Do not go on by reflex.
2. Find out what is running where.
3. Is the mixed state harmful? Then choose the way that is quicker and was tried: usually back.
4. Otherwise find the cause, and then finish it.

Afterwards: the release must be able to stop in the middle without damage. See `rollout`.

## The wrong version is running

Signs: the page looks like before, the repaired thing is still broken. Look for the version on the system itself, and not in the tool. Causes: cache, wrong tag such as `latest`, a server that was left out, another environment. Show the commit in the program, then it takes seconds.

## Works in the test system, not in production

Compare settings by **name** (not by value), rights, versions, amount of data, addresses of outside services. A check at the start helps: the program refuses to start if a setting is missing, and says which one.

## A package was published with a mistake

Publish a repaired version, and mark the bad one as such (`npm deprecate`, `yank` at PyPI). Write into the changelog what was wrong. If a key was inside: replace it at once, because copies exist. Do not think about deleting first.

## The way back does not work

This is discovered during the failure, if nobody has tried it. Then go forward: the smallest possible change, two people, each step said aloud. Write it down as the most important task for tomorrow.

## Pressure to skip steps

Ask which step may be left out, and who takes the responsibility for it. Usually it becomes clear that reading again and looking at the real system take ten minutes together. These two are never left out.

## After the release something is strange

Do not wait for certainty. If the strange thing began with the release and harms users, go back first. Then `incident`, and only afterwards the cause.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

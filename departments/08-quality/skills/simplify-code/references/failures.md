# When simplifying gets difficult

## There are no tests

Do not start with the largest cut. First record the behavior at the edge, where it can be compared: requests and answers, files, rows. See [safety net](net.md). If this is not possible either, only do steps that cannot change anything: delete code without callers, rename with a tool, leave early. Report the rest as a wish, with the reason.

## Nobody knows why it is there

A strange line has a reason in most cases: a customer, a broken device, a law, an old mistake.

1. `git log -S "text of the line" -- file` shows when it came in.
2. Read the commit, the ticket and the changes of the same day.
3. Ask the people who were there.
4. No answer: leave it in, write a test and a comment, "reason unknown, came on 2023-04-02 with commit ...".

Cut it only if the harm would be small and you would notice it at once.

## Something outside uses it

Public functions, addresses, fields, settings, file formats. Here "same behavior" also counts for strangers. The way: announce it, mark it as old, count the use, set a date, and only then remove it. That is its own task, see `api-design`.

## After simplifying, it is slower

Some ugly code is ugly because it was measured. If there is a limit, measure before and after. If the slow version is clearer and still fast enough, keep it, and write this down. If not, take the step back and add a comment with the number.

## The others find it less clear

Simple is judged by the reader, and not by you. If two people stumble at the same place, the step was no gain. Often a pattern is missing that the team knows, or you used something of the language that nobody else uses.

## The change gets too large

More than 400 lines or more than one day: cut it. Good borders: first only delete, then only move, then merge. Each part can go live alone.

## You found a mistake

Very common. Write it down: place, input, result. Pin today's behavior, finish simplifying, and repair the mistake in its own change. If it is dangerous, change the order: first repair it, then simplify.

## "Let us write it new"

Tempting, and nearly always more expensive than thought. The old code knows cases that nobody has written down. Ask: can we get 80 percent of the gain by deleting and merging? If it really has to be new, that is a project with a plan, see `architecture`.

## An agent simplifies too much

Typical signs: checks of inputs are gone, errors are swallowed, tests have been "adapted", and everything is in one commit. Give small orders: "Delete functions without callers in this folder. Change nothing else. One commit for each." And read the red lines.

## It comes back

After three months, everything is heavy again. Then the order was the reason: "flexible", "for later". Write into the rules of the project: the second user decides about the general solution, and not the first one. A limit for file length in `quality-bar` reminds everybody.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

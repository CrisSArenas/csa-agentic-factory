# When docs and product drift apart

## Everything is old

200 pages, half of them wrong. Do not repair them one after another.

1. Look at which pages are really read (numbers, or ask the support).
2. Repair the ten most important ones completely.
3. Mark the rest: "Not checked since 2025."
4. Delete after a quarter what nobody has asked for.

A small correct set of docs beats a large doubtful one.

## Nobody writes

Usually it is not laziness: it is not clear where, for whom and when. Make the step small: the docs are changed **in the same pull request** as the code. The reviewer asks one question: "Which page is wrong now?" For the first version, an agent can write a draft from the change. A person tries it out.

## Two pages contradict each other

First find out how it really is, by trying it. Then choose one page as the home of the fact, and put a link on the other. Do not repair both: next time you will forget one.

## Several versions at the same time

Customers have version 3, 4 and 5. Show clearly at the top for which version the page is. The newest one is the standard for search engines. Keep old docs only as long as the version is supported, and then an obvious note. Inside one page, use "since 4.2" only if it is really necessary.

## The product is wrong, and not the docs

The page describes something sensible, and the program does something different. Then this is a bug, or a decision that is missing. Do not adapt the docs quietly. Ask the owner: which one counts?

## People do not read it

Look at where they are when they have the question. Usually in the program itself. A good error message with the solution is worth more than a page: "`DATABASE_URL` is missing. Copy `.env.example` to `.env`." Put the sentence there.

## The same question again and again

Collect the question in the exact words of the people. Does the page exist? Then the title is wrong, or nobody finds it: use their words. Does it not exist? Write it. Best of all, change the product so that nobody has to ask any more.

## The agent invents things

It described a setting which does not exist. Ask for a source for each statement: file and line, or the output of a command. Statements without one are deleted. `check_docs.py` and the comparison of the settings find a part of it, trying finds the rest.

## Something secret was in the docs

A real key, a name of a customer, an internal address. Replace the key first, then clean the page, and then look for copies: archive, search engine, downloads, history. See `secret-sweep`. Afterwards: fixed sample values in one list, which everybody uses.

## Generated docs that nobody understands

A list of 300 functions with the comment "gets the value" is complete, and useless. Keep it for looking up, and write five instructions for the most common tasks by hand.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# When the audit gets difficult

## There are 5,000 tests

Do not read them. Start with the worst things and break on purpose. That shows in two hours more than a week of reading. Then look only at the tests that should have rung, and did not. Patterns repeat: three empty tests from the same folder mean that there are more.

## There are hardly any tests

Then the audit is short: everything is a hole. Do not ask for 500 tests. Propose five: one for each of the worst things, through the real entrance. Then the rule: each repaired bug brings its test. After half a year, the net is thick exactly where things break.

## The tests touch something real

The test run writes to a real database, sends mails or makes payments. Stop. Tell the owner at once which system and since when, without printing any keys. First separate the systems, then go on. Tests that are started with real keys are an open door.

## Nobody has time for repairs

Show the price. Made-up calculation: 12 people, each waits twice a day for 15 minutes because of a repeat. This is 12 x 2 x 15 = 360 minutes, so 6 hours each day. Then ask for only one thing: unreliable tests get repaired first. You feel this gain in the same week.

## "We need 90 percent coverage"

Ask what it is for. Show an example: a test without any check that runs 100 percent of a function. Offer something better: no change may lower the coverage of the **changed** lines, and for the core there is a list of the worst things with proof. If the number is required by a contract, fulfil it, and report both.

## People love their test

"But I wrote it after the big failure." Then ask what it should protect. Often a smaller and better test can do the same. Delete only when the new one has been seen red.

## The test is red, and nobody knows if it is right

Look into the spec and the history. Three possibilities: the code is wrong, the test is out of date, or the rule was never decided. In the third case, the owner decides, and the answer goes into the decision log. Never adapt the expected value only because then it is green.

## Only red in CI

Compare in this order: version of the language and the packages, time zone, language settings, number of processors, order, capital letters in file names, leftover files on your own computer. Run it at home in the same container. See `ci-setup`.

## The program cannot be tested

Everything hangs together, the clock and the database are fixed inside. Test from outside first: a real request, a real answer. Then loosen one place at a time, see `refactor`. Do not rebuild the whole program for tests.

## An agent wrote the tests

Look for: tests that repeat the code line by line, stand-ins for everything, expected values copied from the output, adapted tests after a change. Ask the agent to break the code and show which test turns red. Without that output, the tests do not count.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

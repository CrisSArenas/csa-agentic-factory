# When it goes wrong with money

## The bill explodes, today

1. Which key, which feature, since what hour?
2. Lower its limit, or switch it off. The other ones go on
3. Loop (one run with 900 steps), abuse (one user), key stolen (unknown addresses), release?
4. Key stolen: exchange, `security-incident`
5. Talk to the provider. Early, honestly

Later: why did no limit stop it? That is the real fault.

## Loops

| Sign | Remedy |
|---|---|
| The same call with the same parameters, 3 times | Stop, tell the model that it has already done it, then end |
| Error of a tool, again and again | Error that says what to do. At most N |
| "Almost done", for 60 steps | Limit for steps and money, hand back what is there |
| Two agents thank each other | Only one may begin |
| Library repeats 5 times, and your code 5 times = 25 | Only one place |

## Saving, and it became worse

- Smaller model: 9 of 100 more mistakes, nobody has measured. People correct
- History cut off: it asks again, and calls tools once more. More steps
- Output limited: answers are cut off, JSON breaks, repeat. Look at the reason for stopping
- Shorter descriptions of tools: takes the wrong one
- Pieces from search reduced from 10 to 2: "not found"

Always look at the price of the **result**.

## Caching does nothing

See [cache](cache.md): time stamp, order, pause, too short. The fifth case: it works, and the history grows even faster.

## Free users

1,000 friendly, and one script. Limit for each account, and for new ones a smaller one, limit for each address, and a check for registering. Price for a user at the limit must be bearable: limit x users.

## It is cheap, and nobody needs it

0.002 a call, at each opening of the page, for a summary that nobody reads. Ask: how many have opened it? Calculate only on a click.

## Budget only as a message

Mails about budgets come hours later. Limit in your own code, **before** the call: sum of today + highest price of this call > limit -> no. With a counter for all machines together.

## Wrong things are saved

Two weeks of work for 40 a month. First multiply: share x possible saving x price a month. Below a day's wages: leave it.

## Nobody is responsible

Each feature has an owner who sees its curve. What belongs to everybody belongs to nobody.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

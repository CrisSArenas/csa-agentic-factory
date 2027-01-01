# Landing zone failures: sign, cause, proof, repair

## A. A rule stops too much

| Sign | Cause | Repair |
|---|---|---|
| Everything fails in one region, also login or certificates | The rule for regions also hits **global** services (IAM, Route 53, CloudFront, Support) | Except them. Take the list of the provider as a start |
| A service of the provider itself is refused | It works with its own identity | Exception for services (`aws:PrincipalIsAWSService`) |
| The pipeline cannot do anything anymore | It is hit by a rule meant for people | Exception for exactly this role, and protect who may use it |
| One team says: "It worked yesterday" | A new rule at the top, without a message | Tell it before, a report mode of two weeks, a list of who would be hit |
| Nobody can repair it, because the repair is refused too | The rule also hits you | In AWS: the management account is not hit. In Azure and Google: the emergency account. **Try it before** |

## B. Nobody uses it

Signs: a credit card of a team at the same provider. Cause: the official way takes three weeks. Measure the time from the wish to the account. Repair the offer, and not the people.

## C. Old things move in

Moving an account into the organization is a few clicks. What then happens:

1. All rules apply at once. First into a folder **without** hard rules, and look at the reports.
2. The bill now comes from above. Contracts, credits and reserved capacity: ask before.
3. Permissions that name the **old** organization no longer fit.
4. Users with keys: list them, with the last use.
5. Then step by step into the right folder.

Moving resources between accounts is another thing, and mostly means: build new, copy data, switch over.

## D. Logs

| Sign | Cause |
|---|---|
| A region is missing | It was only switched on for some. Always all, also the unused ones. Attackers like the unused ones |
| "Who read this file?" cannot be answered | Data accesses are off by default. Switch on for storage with sensitive data. It costs |
| The log account is full of cost | Data events for everything. Choose |
| Logs can be deleted by the administrator | Lock on the storage, other people |

## E. Network

- Address ranges overlap with the house or with a bought company. See `ip-planning`. Hard to repair later.
- All traffic goes through the center, and the bill for it is larger than for the machines. Private endpoints for storage in each network.
- The center is down, and with it all applications. Was it built in several zones?
- Names: inner zones are only known in one network.

## F. Accounts

- An account without an owner. The person left. So the owner is a **group** with a mail address of its own.
- The mail address of an old account belongs to a private person. Change it first.
- A closed account still costs: reserved capacity, marketplace.
- Limit for the number of accounts. Ask for more in time.

## G. Code and truth are different

Somebody clicked in the console of the base. In the base, this is worse than elsewhere, because it is valid for all. Check each night. And take away the right to click: only the pipeline may change, and people only read.

## H. It grew by itself

| Sign that it is time to clean |
|---|
| More exceptions than rules |
| A rule that nobody can explain |
| The platform team answers more than 20 tickets a day |
| A new account costs more than 50 each month while it is empty. Look at what the base puts into each one |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

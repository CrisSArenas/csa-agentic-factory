# Example: the price list that disappeared every night

*The case is made up. The numbers add up.*

**Call:** "Every night between 2 and 4 our shop interface is slow. We ordered a second database. It did not help."

## 1. Count

| Route | Requests from 2 to 4 | Time of the database |
|---|---|---|
| Product by number | 1,180,000 | 71% |
| Search | 64,000 | 22% |
| Everything else | 31,000 | 7% |

One account sends 96% of the requests for products. It was opened in October, with a trial, and has never ordered.

## 2. What is it?

The numbers are asked in order: 100001, 100002, 100003. So a program reads the whole list, 1.1 million articles, every night. It asks for each article alone, because our list allows at most 100 on a page, and the program wants the stock too.

## 3. A wrong idea, given up

"Block the account, done." The head of sales looked at the name: it belonged to a price comparison site, and the contract was being prepared. They bring 4% of all orders, under another account. Blocking them would have cost more than the slow nights.

So the question became: how does a friend get this data in a way that costs nothing?

## 4. The better way

| For | Solution |
|---|---|
| The partner | One file each night with all prices and stocks, 38 MB, behind their own key |
| Changes during the day | A list "changed since", at most 1,000 on a page |
| Everyone | Limit for products: 120 a minute and 5,000 a day for each account, 20 a minute without login |

The busiest normal customer had 31 requests a minute. So 120 is nearly four times as much.

## 5. First only the log

Two weeks. Would have been refused: the partner, two programs from unknown accounts, and one real customer, a workshop with its own ordering program: 7,400 requests a day. They got a call, and then the file too. They had not known that there is a better way.

## 6. Switched on

The partner had moved to the file on day 9. The two unknown programs got 429. One of them opened 40 accounts on the next day, each below the limit.

That was expected. New accounts without an order now have 500 a day. And a limit for all accounts without an order together: 50,000 a day. After four days it was quiet.

## 7. Result

| | Before | After |
|---|---|---|
| Requests from 2 to 4 | 1,275,000 | 88,000 |
| Slowest 1% | 6.4 s | 0.3 s |
| Customers who were blocked wrongly | - | 0 |

1,180,000 + 64,000 + 31,000 = 1,275,000. The second database was given back.

**What stays:** an alarm when one account causes more than 20% of the load of a route. It rang once since then. It was the new app of the company itself, which asked for the same list twice.

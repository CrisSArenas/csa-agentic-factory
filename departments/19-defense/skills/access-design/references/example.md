# Example: an application for craftsmen gets one place for rights

*The case is made up. The numbers add up.*

**Order:** "We have 300 companies as customers. Each has workers and bosses. Now accountants from outside should see invoices. Where do we add that?"

## 1. Where are the rights today?

71 ways in: 58 routes, 6 exports, 4 jobs, 3 file handlers. Beside each one the line that checks the owner:

| Found | Ways |
|---|---|
| Company is checked in the query | 44 |
| Company is checked after loading, in the code | 16 |
| Only the login is checked | 9 |
| Nothing | 2 |
| **Sum** | **71** |

The eleven last ones were tried with two invented companies. Seven showed foreign data: five exports, one file handler, one route for statistics.

## 2. Stop

This is no longer a design task. 14:20, `soc-lead` is informed. The seven ways are switched off within the hour. The logs of 90 days show who used them: always their own company, except for one case in October. A worker had typed a wrong number in an export and received the list of another company, 31 addresses. The person for data protection takes over.

## 3. The table

| Thing, action | Worker | Boss | Accountant | Support |
|---|---|---|---|---|
| Job, read | own jobs | own company | no | with reason, 1 hour |
| Job, change | own, until approved | own company | no | no |
| Invoice, read | no | own company | companies that invited them | with reason, 1 hour |
| Invoice, change | no | own company, until sent | no | no |
| Member, invite | no | own company | no | no |

Signed by the head of product. One question took an hour: may a worker see the price of a job? The answer was no. Until then, they could.

## 4. A wrong idea, given up

The first draft had a role "accountant" for each company, so 300 roles. An accountant with 40 clients would have needed 40 accounts. So not a role, but a **relation**: accountant A is connected to company B, for a day, invited by a boss. Ending it is deleting one line.

## 5. One place

The company comes from the login. Rules in the database refuse every row of another company, for all 71 ways. The role decides about the action in one function, `may(person, action, thing)`. 16 checks in the code were deleted.

## 6. Only logging first

Two weeks with one month end: 212 times "would refuse". 190 came from one job that runs for all companies. It got its own identity. 21 were a deputy of a boss, a case no one had thought of. It became a line in the table. One was a real mistake. 190 + 21 + 1 = 212.

## 7. Proof

34 tests with the wrong person. All were red when the rules were switched off, and green with them. A test with two companies at the same moment, 1,000 times: no mix-up.

**Later:** the next wish, "customers should see their jobs", took a line in the table, a relation and four tests. One day.

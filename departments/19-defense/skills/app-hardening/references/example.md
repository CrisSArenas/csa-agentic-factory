# Example: a booking application in five days

*The case is made up. The numbers add up.*

**Order:** "Our booking app goes to a hospital group in six weeks. We have five days for security. What do we do?"

## Day 1: what matters

Three sentences: patient names and appointments. Interested: curious people, criminals who sell data. Never: one clinic sees patients of another.

Level 2, signed by the head of product.

Search in the code, one hour:

| Question | Found |
|---|---|
| Queries glued together | 7, all in reports |
| Raw HTML | 3 |
| Routes without a schema | 31 of 64 |
| Secrets in code | 1, an email key |
| Calls to addresses from users | 1, "import calendar from link" |

## A wrong idea, given up

The team wanted to begin with the headers: "That is visible in every test on the internet, and it takes an hour." It is true that the hospital might look at this first. But a grade in an online test says nothing about patients of another clinic. So the headers came on day 4. On the evening of day 1 the mail key was replaced, because that could not wait.

## Day 2: the large things

7 queries got parameters. Two of them sorted by a column from the address, so there is now a fixed list of five columns. The 3 places with raw HTML: two were needless, one shows a text written by clinics, and it goes through a cleaner.

The calendar import was the most dangerous line. A user could give any address, and the server would fetch it, also addresses inside your own network. Now: only `https`, only public addresses, checked after each redirect, 5 seconds, 2 MB.

## Day 3: the border

Schemas for 31 routes. During this work, four routes showed up that accepted `clinic_id` from the browser. That belongs to `access-design`, and it became the most important point of the week: the clinic now always comes from the login.

## Day 4: settings

Headers set, the content policy on "report only". It reported 212 times in one day, 209 of them from one old tool for statistics that no one looked at any more. Removed. Error pages show a number. Debug in production stops the start.

## Day 5: proof

19 tests, each seen red once. The three most important:

- A user of clinic A asks for an appointment of clinic B: 404
- A request with an extra field `clinic_id`: 400
- A calendar address inside your own network: refused, and nothing was sent

The list with owner and date went into `security-acceptance`. Open: two requirements about logs, with a date in March.

**Two weeks later** the policy was switched on. Headers check: clean. The hospital asked 40 questions. 36 had a test behind the answer, 4 got a date. 36 + 4 = 40.

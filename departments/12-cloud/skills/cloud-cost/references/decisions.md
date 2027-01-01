# Cost decisions

## What first?

| Line of work | Effect | Risk | Time |
|---|---|---|---|
| Switch off what nobody uses | High | Low, if you first stop and wait | Days |
| Test environments at night | High | Low | Days |
| Rules for logs and storage | Middle | Low | Days |
| Sizes | High | Middle | Weeks |
| Commitments | High | **Cannot be undone** | One signature |
| Spot | High for the right thing | Machines disappear | Weeks |
| New design | High | High | Months |

Is it worth it? Saving in a year against the days of work. 40 a month are 480 a year. That is less than one day of work. Leave it.

## Commitments

| | AWS | Azure | Google Cloud |
|---|---|---|---|
| Flexible, by money for each hour | Compute Savings Plans | Savings plan for compute | Flexible committed use |
| Bound to a kind of machine, cheaper | EC2 Instance Savings Plans, Reserved Instances | Reservations | Resource based committed use |
| Databases | Reserved, Database Savings Plans | Reservations | Committed use |

How much?

```
1. Use for each hour of the last 60 days, after cleaning and making smaller
2. The lowest hour, not the average
3. Of it 60 to 70%, for one year, without or with part payment
4. In the next quarter the next part
```

So one contract ends each quarter, and you are never bound completely. Two numbers to watch: **used** (goal above 95%), and **covered** (70 to 80% is good). 100% covered means that you pay for quiet hours.

Three years only for things that surely stay: the base of the database, for example. Before each signature: is a move planned? New kinds of machines? Talk to the teams.

## Who pays?

| Step | |
|---|---|
| 1. Show | Each team sees its cost. This alone lowers it |
| 2. Explain | Differences with a reason |
| 3. Charge | Their budget. Only if the numbers are right, otherwise there is war |

Shared things (network, logs, platform): by use, if it is easy to measure. Otherwise by a fixed key, simple and known. Not by a formula that nobody understands.

## Labels

Four that are demanded: `owner` (a group), `app`, `env`, `cost-center`. Without them, nothing is made. Accounts for each application make most labels unnecessary. Labels do not work backwards: what was not labelled in March stays unknown in March.

## Spot

Good: builds, tests, computing in parts, additional copies of a website beside fixed ones. Not good: databases, the only copy, work of ten hours without saving in between. The program must end cleanly within two minutes (AWS), or 30 seconds (Azure, Google).

## Is the cloud right at all for this?

Constant load, large amounts of traffic, no need for special services: rented servers can cost a third. Calculate honestly: people, night duty, backup, exchange of hardware, and the time of the move. For a small team, the cloud mostly wins. For 200 machines that do the same day and night, perhaps not.

## Planning a new thing

Three columns: normal month, busiest month, ten times as much. For each: what rises with the customers, what with the **data**, what not at all? The line that rises with the data is small today, and the largest in three years.

## Checked

Checked on 2027-01-01: [Savings Plans](https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html), [budgets in AWS](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html), [budgets in Google Cloud](https://cloud.google.com/billing/docs/how-to/budgets), [FOCUS](https://focus.finops.org/focus-specification/), [FinOps framework](https://www.finops.org/framework/), [price of NAT](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-pricing.html). Shares are rules of thumb.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

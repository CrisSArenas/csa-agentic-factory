# Landing zone decisions

## Which tree?

```
Organization
  Security       log archive, security tools          only the security team
  Shared         network, names, images, pipelines    platform team
  Applications
    Production   shop-prod, pay-prod
    Test         shop-test, pay-test
  Sandbox        for trying out: small budget, cleaned each month, no way to the company network
  Exceptions     things that really need other rules, each one with an end date
  Parking        accounts that are being closed
```

By **rules**, and not by the chart of the company. Two folders make sense only if other rules apply to them.

## How many accounts?

| Question | If yes, a new account |
|---|---|
| Another stage (test, production)? | Yes, always |
| Another application with another team? | Yes |
| Other sensitivity of data? | Yes |
| The same application, only another region? | No |
| The same team, a small tool? | A shared one for small things |

30 accounts are normal for 10 teams. That is no problem if they come from code.

## Center for network, or not?

| | Center (hub) | Every application alone |
|---|---|---|
| Good | One place for lines, inspection, logs | No common fault, cheap, simple |
| Bad | Price for each GB, a bottleneck, a team for it | Connections to the house are made many times |
| Take it if | Own data center, rules demand inspection | Everything speaks through public APIs with login |

Private connections between two applications (PrivateLink, Private Service Connect) are often better than joining two networks. Then only one port is visible.

## Hard rules or reports?

| Kind | Example | For |
|---|---|---|
| Stops (SCP, deny policy, organization policy) | Region, public storage | Few things where there is never a good reason |
| Repairs by itself | Switches on encryption | Careful: it fights with the code of the teams |
| Reports | No label, old version | The rest |

Each hard rule has: reason, owner, way for an exception, and a good error text. "AccessDenied" without a reason costs a team half a day.

## Names

`company-application-stage-region-what-number`, and the same order everywhere. Names cannot be changed for many resources. Everything that changes (owner, cost center) is a **label**, and not in the name.

## Which tool?

| | Good | Know |
|---|---|---|
| Ready-made of the provider | Quick, supported, checked | Opinions built in. Own changes are difficult |
| Terraform with own modules | You understand all of it | You care for all of it |
| Both: base ready-made, rest with own code | The normal case for the middle | Write down who is responsible for what |

## One cloud, or several?

One, for almost everybody. A second one doubles: knowledge, rules, login, network, and brings only the services that both have. Good reasons: a bought company, one really better service (and then only this one), a law.

"So that we can switch" is no reason. For that: containers, PostgreSQL, standard formats, code. That is enough to switch in months.

## Who does what?

| Platform team | Application team |
|---|---|
| Accounts, login, rules, lines, logs, templates | Everything **inside** of its account, and its bill |
| An offer that is so good that it is used freely | May leave it, and then carries it alone |

## Which region?

Law and contract first. Then distance to the users. Then: does it have the services that you need, and three zones? Then the price. A second region only for the backup at first.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# The audit log in your own program

Nobody else can build it. And in many incidents, it is the only thing that says which **customers** were affected.

## Which events?

| Always | |
|---|---|
| Login: success, failure, new device, second factor changed, password reset | |
| Rights: role given, taken, invitation, new API key | |
| Support looks into an account of a customer | With a reason. Customers ask for it |
| Export, mass download, report with personal data | With the **number** of records |
| Changed: bank details, mail address, payment | Before and after, sensitive things shortened |
| Deleted | |
| Refused because of missing rights | Many of them by one account: somebody is trying |
| Settings of the program, logs on or off | |

Not: each click, each reading of a single normal record. Exception: health, money, where the law asks for it.

## One line

```json
{
  "time": "2026-05-04T08:14:03.512Z",
  "event": "customer.export",
  "result": "allowed",
  "actor": { "type": "user", "id": "u_812", "role": "support" },
  "on_behalf_of": { "tenant": "t_31" },
  "target": { "type": "customer_list", "id": "list_9", "count": 18240 },
  "source": { "ip": "203.0.113.7", "device": "d_44", "session": "s_9f2c" },
  "request_id": "01HX...",
  "reason": "ticket 4711"
}
```

- Ids, and not names. The name is looked up when needed
- `count` turns "somebody exported" into "18,240 people"
- `on_behalf_of` for support, scripts, agents. An AI agent is an own kind of actor, **with** the person for whom it acts
- `result` also for refused ones

## How is it written?

1. In the **same transaction** as the change, into a table for outgoing events. Then away. So nothing can be changed without a line
2. Only adding. The program has no right to change or delete
3. Out of the machine within seconds, into the central place
4. If logging fails: for rights and money, refuse the action. For others: go on, and ring
5. Foreign text is data: line breaks and control characters out, length limited. Otherwise somebody writes his own lines

## For customers

Companies want to see and fetch **their** audit log (page, API, stream). It sells, and it saves you questions. Strictly by tenant: a test that proves it.

## Test

- Each event in the table above has a test: action -> line with these fields
- Test with a password and a token in the input: not in the log
- Role "administrator of the database" tries to delete a line: not possible, or it is noticed (chain of checksums, lock)

## How long?

Security: 12 months. Money: by tax law. Personal data inside: as short as the purpose allows. If a person wants to be deleted: the line stays, and the id leads nowhere.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

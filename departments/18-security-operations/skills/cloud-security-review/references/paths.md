# Typical ways, and where to cut them

Written for defenders. To prove one, settings are enough. Active trials need a yes in writing, and a `SCOPE.md`.

| Way | Cut where it costs least |
|---|---|
| Program with a hole -> metadata service -> role of the machine -> storage | Metadata in the safe version, role for exactly one storage |
| Key in git -> user with wide rights | No long keys. Scanner before the push |
| Pull request of a stranger -> pipeline -> role with everything | No secrets for foreign pull requests, condition with environment |
| Small role -> may pass on roles and start a function -> administrator | Names of the roles that may be passed on |
| Test account -> trust or common network -> production | No trust from test to production |
| Supplier broken into -> their role in your account | External id, reading only, end date, rule for strange use |
| Public snapshot of a database | Block for the account, encryption with an own key |
| Pod -> token of the node -> all secrets of the cluster | Identity for pods, close the metadata address |
| Person with the right to reset -> administrator | The group counts as administrator |
| Old name -> takeover -> login page that looks real | Clean names |
| Logs can be switched off by the same account | Log account, policy at the top |

## How do I find ways?

Draw three columns:

```
reachable from outside | identity on it | what this identity may do (also over others)
```

Draw lines. Who comes from left to right? Tools that do it: PMapper, CloudFox (only reading, on your own accounts), the graph of your security product. But by hand over the 20 most important identities, one learns more.

## The best cut

Count for each change how many ways disappear.

| Change | Mostly cuts |
|---|---|
| No long keys | 3 |
| Metadata in the safe version everywhere | 2 |
| Pipeline: two roles, condition with environment | 2 to 3 |
| Names instead of `*` for passing on roles | 2 |
| Block for public things at the top | 3 |

Five changes, and most of the ways are gone. This is the sentence for management.

## Would somebody notice?

For each way: at which step would which alarm come? "At none" makes a small way large. Often a rule is ready quicker than the repair: `detection-rules`, starter set.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

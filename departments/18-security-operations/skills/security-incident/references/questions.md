# How far does it reach?

Begin with what you know for sure. Each answer gives new things to ask for. Write each find with time, source, and how sure.

## Six things to ask for, everywhere

| Known | Ask |
|---|---|
| Account | All its logins: from where, with what, to where |
| Address | Which other accounts did it use? |
| File (checksum, name, place) | On which machines? First time? |
| Machine | Who logged in, where did it connect to? |
| Name or address outside | Who else talks with it? |
| Time | What else happened an hour before and after? |

## Doors for coming back

| Place | Look for |
|---|---|
| Directory | New accounts, members of powerful groups, changed policies, new trusts, `krbtgt`, certificates |
| Entra, Okta, Google | New second factors, apps with consent, secrets at apps, federated domains, rules with exceptions |
| Mail | Forwarding, hidden rules, delegates, transport rules |
| Cloud | Users, keys, roles with foreign trust, functions, machines in unused regions, switched off logs |
| Linux | `authorized_keys` of all users, timers, cron, services, `/etc/ld.so.preload`, changed programs |
| Windows | Tasks, services, Run keys, WMI events, tools for remote help |
| Git and CI | Keys, runners, webhooks, workflows, packages, deploy keys |
| Network | VPN accounts, firewall rules, devices at the edge with old firmware |

Tools for remote help that belong to nobody are one of the most frequent doors.

## Were data taken?

Look for: large amounts going out compared with the normal day, archives (`.zip`, `.7z`, `.rar`) in strange folders, tools such as `rclone`, uploads to storage services, exports in programs, many downloads by one account, snapshots shared with a foreign account.

**No trace is no proof.** If the logs cannot show it, say: "we cannot rule it out". This sentence matters for the duty to report.

## Since when?

The first find is almost never the first time. Go back until nothing strange is there for two weeks. Are the logs shorter than that? Then say it: "at least since ...".

## The table for the lead

```
Time UTC | system | account | what | source | sure / probable / guess | who found it
```

And four lines at the top, always current:

```
Way in:     known / probable / unknown
Since:      at least ...
Has:        accounts, machines, rights
Took:       known / cannot be ruled out / no sign, and these logs were looked at
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

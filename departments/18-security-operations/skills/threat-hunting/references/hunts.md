# Twelve theories

Adapt each one to your house. Order: most useful first.

| # | If somebody were inside ... | I would see ... | Source |
|---|---|---|---|
| 1 | They use a stolen session | One session, two countries or browsers | Sign-ins, also non-interactive |
| 2 | They make a second door in the login service | New secrets at apps, new second factors by accounts with power, new trust | Audit |
| 3 | They live in the mail | Rules with empty names, forwarding, apps that read many mailboxes | Mail audit |
| 4 | They use tools for remote help | AnyDesk, ScreenConnect and others where IT does not use them | EDR, DNS |
| 5 | They call home | The same address, at very regular times, small amounts, seldom visited by others | DNS, proxy, flows |
| 6 | They look around | One account logs in to many machines for the first time, asks the directory for everything | Login, EDR |
| 7 | They collect passwords | Access to the memory of the login process, browser stores, many service tickets, search for "password" in wiki and files | EDR, directory, wiki |
| 8 | They take data away | One machine sends ten times its normal amount, archives in strange folders, `rclone` | Flows, proxy, EDR |
| 9 | They sit in the device at the edge | New accounts, changed settings, connections **from** the firewall into the inside | Logs of the device, flows |
| 10 | They use the cloud | Key from a new place, regions never used, snapshots shared with strangers | Cloud audit |
| 11 | They wait in the pipeline | New runner, changed workflow, secrets read at strange times, packages with install scripts | Git, CI |
| 12 | They use what everybody uses | `certutil`, `mshta`, `rundll32`, a download piped into a shell, with a parent that never does that | EDR |

## After news about a supplier or product

1. Do we have it? Which version, where, since when? Ask the list, and then the network too
2. What does the maker say about signs, and since when was it used? Begin **a month earlier**
3. Search for the signs backwards, in all logs that you have
4. Then the behavior: what would somebody do after it? Theories 2, 6, 8
5. Update, and search **again** after a week: the door may be closed, and the visitor inside

## A calendar

| Month | |
|---|---|
| January, July | 2 and 3, login and mail |
| February, August | 10, 11 |
| March, September | 5, 8 |
| April, October | 9, 4 |
| May, November | 6, 7 |
| June, December | What hurt in our last incidents |

## Checked

Checked on 2027-01-01: [MITRE ATT&CK, version 20](https://attack.mitre.org/resources/updates/) for names and descriptions of techniques, [D3FEND](https://d3fend.mitre.org/) for defenses.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

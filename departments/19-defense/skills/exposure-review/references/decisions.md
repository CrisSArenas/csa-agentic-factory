# May it stay open?

Ask the three questions in this order. Most lines are decided by the first one.

1. **Who needs it from the whole internet?** "Our customers" is an answer. "Me, from home" is not.
2. **What happens if a stranger gets in here?** Think of the data behind it and of what the machine can reach.
3. **Who would notice, and who repairs it?** A system without an owner may not be open.

## Better ways

| It is open because | Better | Why |
|---|---|---|
| Administrators work from home | Access by identity, or a VPN with a second factor | Passwords for administration pages are tried all day long |
| A supplier maintains one machine | One screen in the browser, one person, for hours | You see who it was, and it ends by itself |
| A tool needs the database | The tool connects from inside outwards, or uses a read-only copy | The database never has to be reachable |
| Two systems of different companies talk | Fixed partners with certificates, and a right for exactly this | An address alone proves nothing |
| A test system is shown to a customer | A login in front of it, invented data, an end date | Test systems are forgotten within weeks |
| A bucket holds files for download | Signed addresses that expire, or a page in front | A public list shows everything to everyone |
| "It has always been like this" | Close it for two weeks | If no one calls, it was not needed |

## What may stay, and how

A thing that stays open gets six lines in the table:

| Line | Example |
|---|---|
| Reason | Customers order here |
| Owner | Shop team, and a person who can be called |
| Version | Supported until ..., updates by machine |
| Protection | Login, limits, a filter in front, no administration on this address |
| Seen by | Alarm for errors and for strange logins |
| Next look | 1 July |

## Order of closing

| Situation | Choice | Reason |
|---|---|---|
| A database, remote desktop or administration page is open without protection | Close it now, tell people afterwards | Strangers find it within hours |
| A page with an unknown owner | Announce it, close it in two days | Someone may need it, and you will learn who |
| Something at a supplier | Write to them with the exact line, and ask for a date | It is their system |
| A large old system that customers still use | A protection in front of it, and a plan with an end | Closing would stop the business |
| Signs that a stranger was already there | Touch nothing, call `soc-lead` | Closing warns them and destroys traces |

## Numbers that help the management

- Things that answer from outside: before and after
- How many had no owner
- Days from "new and open" to "seen by us"

The third number matters most. It says how long a mistake stays open before you notice. A month is normal at the beginning, a day is good.

Checked on 2027-01-01 against the OWASP pages named in [sources](sources.md).

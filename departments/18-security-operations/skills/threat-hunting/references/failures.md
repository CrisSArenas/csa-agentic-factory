# Hunts that bring nothing

## A. No result, and it feels useless

It is none, if on the page stands: this was looked for, in these logs, from-to, with this query, N rests, all explained. That is knowledge. Without the page, it was a walk.

## B. "We are clean"

Never write this. Write: "In the sign-ins of 90 days, we see no session with two countries. We cannot see: sign-ins before March, and the program X, which writes no log."

## C. Drowning

4,000 hits. Theory too wide, or it is normal here. Make it narrower: only accounts with power, only servers, only new ones. Or count what is most frequent, and take it away with a reason.

## D. One's own people

| Looks like an attack | Is |
|---|---|
| One account on 200 machines in ten minutes | Distribution of software |
| Regular calls each 60 seconds | Monitoring, chat, update |
| `powershell -enc` | Tool of the administration. Ask for its reason, and write it down |
| Large amounts at night | Backup |
| All ports of a network asked | Your scanner |

And **each** of these is also a good hiding place. So: from which machine, with which account, as always? The distribution from a laptop is not the distribution.

## E. Wrong conclusions

- An address from a list was seen. It belonged to somebody else last month. Cloud addresses change owners by the hour.
- "First time" means: first time in **your** logs, and they go back 30 days.
- Time in two zones.
- You only find what is logged. An empty result for PowerShell on machines without this log says nothing.

## F. Found, and made worse

Logged in to the machine "to look". The attacker saw it, and deleted. Or the account of the domain administrator is his now. Stop at the first strong sign. Lead, `security-incident`.

## G. Always the same person

Hunts live from knowledge of the house. Pair: somebody who knows attacks, and somebody who knows the system. Both learn. The best theory often comes from the person who has run the mail server for twelve years.

## H. Nothing changes afterwards

Third time the same gap in the page. So: each hunt has at most three tasks, with a name and date, in the normal list of work. Look at them before the next hunt.

## I. Privacy

Query shows that a colleague visits a page for job offers. That is not your business. Don't export it, don't tell it. Write queries so that they show as little as possible about people: numbers first, names only for the rest.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

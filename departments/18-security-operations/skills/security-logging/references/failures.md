# Logging failures

## A. The hole

| Found in the incident | Cause |
|---|---|
| "Only 7 days" | Default of the service, smaller license |
| Sign-ins are there, and the stolen token is not | Only interactive sign-ins were sent on |
| The server was encrypted, with its logs | No central place, or sent each hour |
| All come from `10.0.0.5` | Address of the proxy |
| "admin" did it | Common account |
| Nobody sees what was **read** | Data accesses are off by default |
| The firewall itself was the way in | It sends no logs about itself |
| From 2:00 to 3:00 nothing | Somebody deleted it, or the way was broken. Nobody had an alarm for silence |

## B. Too much

- Three sources make 80% of the volume. Which ones, and which question do they answer?
- Levers: leave out kinds of events (health checks, kernel chatter), shorten fields, put equal lines together, cheap storage instead of the SIEM.
- Before leaving something out: with the last three incidents. Would it have been missed?

## C. Personal data

| | |
|---|---|
| Names, addresses, places are in it | That is mostly allowed for safety, with purpose, time, and access rules. Write it down |
| Somebody uses it to check when people begin to work | Not allowed without a legal reason. Access only for a case, with a log of the access |
| Contents of mails, chats | No |
| Somebody asks for their data | Logs belong to it. Plan how |

## D. Secrets in the log

Found by search for: `password=`, `Bearer `, `AKIA`, `-----BEGIN`, `token=`. Then: change the secret, first. Delete the lines (this is one of few reasons to delete in the store), repair the source, look who could read it.

Most frequent sources: addresses with tokens, error messages with the complete request, command lines with `-p`.

## E. Nobody can read it

Five forms for time, `src`, `source_ip`, `client.address`. One scheme at the entrance, translated there. And an example beside each source: what does a normal day look like?

## F. It was switched off

Somebody searched for speed, or saved money, or was an attacker. So each change of logging rings. And each quarter the harmless story is played again.

## G. Trust

Who can delete? The same people who administrate the systems? Then it is no proof against one of them. Own account, other people, lock. For small companies: a storage with a lock, to which two people have the key.

## H. Demand of an audit

"Logs are kept for 12 months" is written in the policy. Show a line from eleven months ago, **fetched** within a day. Many cannot. Try it before the auditor does.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

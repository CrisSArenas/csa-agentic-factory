# Rule failures: sign, cause, repair

## A. It stays silent

Go along the way, with one event that you have made on purpose:

| Step | Ask |
|---|---|
| Did it happen? | Look at the source itself |
| Was it logged? | Is this kind switched on? (PowerShell, command line, data accesses) |
| Did it arrive? | How late? 5 minutes, or 6 hours? |
| Is the field named as in the rule? | After an update: `UserId` -> `UserPrincipalName`. Large and small letters |
| Is it taken apart rightly? | JSON inside of a text |
| Does the time window fit? | Late lines fall through. Look by arrival |
| Is the rule on, and did it run? | Error, limit for time, license |
| Did it ring? | Put together with others, silenced, sent to an old list |

Each of these breaks without a message. So: triggered by a machine each week, and an alarm if the alarm does not come.

## B. It screams

| Cause | Repair |
|---|---|
| One program of the administration | Exception for exactly this: account, machine, path, signature |
| Normal in this company | It is no good sign here. Second condition, or points |
| A scanner of your own | Known addresses, **with** time. Ask if this one is not used by others |
| One event rings 40 times | Group by account and hour |
| A release | Ask the team to announce it |

Before you make an exception: would the attacker fit through it? "Everything in `C:\Tools`" is an invitation.

## C. It rings, and nobody can do anything

The name is `Suspicious activity detected`. No account, no machine, no steps. Each alarm needs: who, where, what, since when, link to the lines, the steps.

## D. It was right, and was closed as harmless

Reasons: the 30th today. Steps missing. "That is always so." Look at closed ones each month, 20 at random, by another person. And after each incident: was there an alarm before? Mostly yes.

## E. Coverage that lies

A colored table with ATT&CK, 80% green. But green means: "there is a rule with this tag". Ask: **tried**, when? For which systems? One of eight ways to do it, or all? Better 30 techniques honest than 300 colored. Begin with those that were used in your incidents and in your industry.

## F. Acts by itself

"At this alarm, close the account." Good for: clear, quick, and can be taken back. Bad: somebody can close the accounts of all directors by typing wrong passwords. Limit: at most N in an hour, never the emergency accounts, and a message to a person.

## G. Rules in the head of one person

Changed by mouse, without a history. So git: rule, test, steps, reason for each exception. Pull request with a second person. The pipeline checks the form, runs the tests, and brings it into the system.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

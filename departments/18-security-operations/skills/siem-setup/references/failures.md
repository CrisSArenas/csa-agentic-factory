# SIEM failures: sign, cause, repair

## A. Logs are missing or late

| Sign | Cause | Repair |
|---|---|---|
| A source is silent since Tuesday | Key ended, rights were cleaned, agent died, disk full | Alarm for silence, for each source, with its normal rhythm |
| Lines arrive after hours | Interface of the maker is slow, queue, limit | Measure: arrival minus time of the event. Rules by arrival |
| Time is wrong by two hours | Local time without a zone | Translate at the entrance |
| Only half of it | Limit for each second, UDP syslog | TCP with TLS, buffer on disk |
| Everything twice | Two agents, or two ways | Number of the event |
| Since the update, fields are empty | The form has changed | Test with example lines each day |

## B. Too many alarms

1. Ten loudest rules. Mostly they make 70 to 80%
2. For each: real share? Zero: off, or points. Little: narrower
3. Put together: all alarms about one account within two hours are **one** case
4. What comes from your own people (administration, scanner, pentest)? Calendar, narrow exceptions
5. Still too many? Then it is the number of people, and not the rules. Say it with numbers

## C. Nobody believes it anymore

Somebody closes 60 alarms in 10 minutes. That is no laziness, that is the 60. Look at closed ones together, each month. Show what was found. Praise "rule is wrong" as a result.

## D. Too dear

| Look at | |
|---|---|
| Three largest sources | Which question do they answer? |
| Jump on one day | Debug, loop, attack |
| Logs of operation in the security system | Out |
| Long fields that nobody reads | Shorten at the entrance |
| 365 days quick | 90 quick, the rest cheap |

Never save first at logins, administration, EDR.

## E. Automation did harm

- It closed the account of the director during a presentation. Limits, list of exceptions **with** an alarm.
- A flow failed, and nobody noticed: an alarm for each failed flow.
- It has more rights than each person. Its key is a target. Few rights for each flow.
- Text from a mail went into a command. Foreign text is data.

## F. The service provider does not help

Sends 30 mails a week: "suspicious login, please check". Ask by contract: who checks, what was ruled out, recommendation? Play an attack, and look together at the result. No change after two talks: another one.

## G. Project without an end

Since a year "connecting". Stop. Take the first five sources, the first ten rules, one person for each morning. Live in four weeks. Everything else afterwards, one source in each two weeks.

## H. Blind without noticing

Cloud accounts that were added later. A bought company. Linux servers without an agent. Once a month: list of everything that exists (cloud, directory, network) against the list of what sends. The difference is the work for the next month.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

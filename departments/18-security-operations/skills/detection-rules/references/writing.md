# Writing a rule

## The template

```yaml
title: Mailbox rule hides messages about payments
id: 1b0d7c9e-2c1c-4a57-9a50-0c6f4f4b8f11
status: test
description: >
  After taking over a mailbox, attackers hide answers to their own false mails.
  They make a rule that moves messages with words about money into a folder that nobody opens.
logsource:
  product: m365
  service: exchange
detection:
  action:
    Operation: [New-InboxRule, Set-InboxRule]
  words:
    Parameters|contains: [invoice, payment, bank, iban, rechnung, factura]
  hide:
    Parameters|contains: [RSS, Archive, 'Conversation History', DeleteMessage, MarkAsRead]
  condition: action and words and hide
falsepositives:
  - People in accounting who really sort. Ask by telephone
level: high
tags: [attack.defense-evasion, attack.t1564.008]
```

Beside it, in the same folder: a test with two lines of log that must be found, and two that must not. And the steps:

```
1. Who, from which address, when was the last login from there before?
2. Name of the rule one sign or empty? Strong sign
3. Call the person (not by mail): "Did you make this?"
4. No, or not reachable: security-incident, playbook "mailbox taken over"
Harmless if: the person confirms it, and the address is known since weeks
```

## The same in KQL

```kusto
OfficeActivity
| where TimeGenerated > ago(1h)
| where Operation in ("New-InboxRule", "Set-InboxRule")
| extend p = tostring(Parameters)
| where p has_any ("invoice", "payment", "bank", "iban", "rechnung", "factura")
    and p has_any ("RSS", "Archive", "Conversation History", "DeleteMessage", "MarkAsRead")
| project TimeGenerated, UserId, ClientIP, Operation, p
```

Take a time window that is larger than the distance between two runs, plus the delay of the log. And search by the time of **arrival** (`ingestion_time()`), otherwise late lines are never seen.

## What makes a condition strong?

From weak to strong, by how much it annoys the attacker to change it:

| | Example |
|---|---|
| Checksum, address, name | Changed in a minute. Only for looking backwards |
| Tool | Hours |
| **Behavior** | "Office starts a shell", "account gives consent for an app and reads 9 mailboxes" |
| Something that should never happen | A bait: an account, a key, a file that nobody uses. Each touch is real |

Baits (canaries) are the cheapest rules with the fewest false alarms. Begin with three.

## Good combinations

- Two weak signs, same account, within an hour
- New **for this account**: country, program, server. Compare with the last 30 days
- Order: failed 20 times, then success
- Rights: new member in a powerful group, by somebody who never does this
- Silence: a machine that sends no logs anymore

## From Sigma to your system

`sigma convert -t BACKEND -p PIPELINE rule.yml`. Then read the result: are the **field names** yours? Foreign rules from SigmaHQ: good ideas, license (DRL) asks for naming the author. Test each one like an own.

## Checked

Checked on 2027-01-01: [Sigma rules](https://sigmahq.io/docs/basics/rules.html), [Sigma specification](https://github.com/SigmaHQ/sigma-specification), [ATT&CK, version 20](https://attack.mitre.org/resources/updates/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

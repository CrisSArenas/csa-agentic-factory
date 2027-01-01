# Identity decisions

## Which second factor?

| | Against false pages | Remarks |
|---|---|---|
| SMS, call | No | SIM can be taken over. Better than nothing |
| Code from an app | No | Typed into the false page |
| Push with a number | Hardly | Better than without the number. Still can be tricked |
| **Passkey on the phone or laptop** | **Yes** | The normal case for everybody |
| **Security key (FIDO2)** | **Yes** | For administrators. Two for each person |
| Certificate on the device | Yes | Companies with managed devices |

Synchronized passkeys (over the account of the phone maker) are good for most people. For administrators: bound to a device.

Passwords, if still needed: long, no fixed change, checked against known stolen ones. No rules about special signs. That is also what the guide of NIST says.

## Introducing passkeys

1. Administrators and IT: four weeks. Find out what annoys
2. Who has a modern device: register when logging in, one click
3. Two ways for each person: phone **and** laptop or key
4. Programs that cannot do it: list, with a plan. Mostly old VPN and mail programs
5. Then take the weak ones **away**. Without this step, nothing was won
6. Lost everything? Reset in person, or with a pass that is valid once and for an hour

Count only: people who **can only** log in strongly.

## Names of the same thing

| | Entra ID | Okta | Google |
|---|---|---|---|
| Access rules | Conditional Access | Authentication policies | Context-aware access |
| Rights for hours | PIM | Privileged Access | |
| End sessions | Revoke sessions, continuous access evaluation | Clear sessions, Universal Logout | Reset sign-in cookies |
| Report mode | Yes | Preview | Monitor |

## Service accounts

In this order: identity of the platform (managed identity, role) -> federation without a secret -> certificate -> secret with an end. Password and "no second factor": a date for its end.

## AI agents

| Question | Answer |
|---|---|
| As whom does it act? | Own identity **plus** the person. Both in each log line |
| What may it do? | Never more than this person, and less if possible |
| How long? | Token for a task, minutes to an hour |
| Who allows dangerous things? | A person, for exactly this action |
| How does it end? | One switch that closes all its sessions |

Not: the agent gets the password or the session of the person.

## Guests and partners

End date by default, yearly review by the person who invited them, no view of the complete directory, same strong login.

## Checked

Checked on 2027-01-01: [passkeys](https://fidoalliance.org/passkeys/), [NIST SP 800-63, revision 4](https://pages.nist.gov/800-63-4/), [blocking device code login](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-authentication-flows), [zero trust (NIST SP 800-207)](https://csrc.nist.gov/pubs/sp/800/207/final).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

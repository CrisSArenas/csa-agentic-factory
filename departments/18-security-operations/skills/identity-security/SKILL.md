---
name: identity-security
description: "Protects logins and accounts of a company: phishing-resistant sign-in, sessions and tokens, access rules, admin accounts, service and AI agent identities, joiners and leavers, help desk resets, and review of Entra ID, Okta or Google. Use for MFA bypass, token theft, conditional access design, passkey rollout, dormant accounts, consented apps, privileged access reviews, or after an account takeover."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Identity security

Attackers do not break in anymore, they log in. With a stolen session, a code that somebody typed in, a friendly call to the help desk. So the password is almost no subject now. The questions are: can the login be tricked, how long does a stolen session live, and what may this account do?

## When to use

- Review of the login service: Entra ID, Okta, Google, and others
- "We have MFA, and it still happened"
- Passkeys, access rules, administrators
- Accounts that belong to nobody, apps with consent, keys of services and agents
- Just now an account was taken over: `security-incident`
- Rights inside of a cloud: `cloud-identity`. The directory in the house: `active-directory`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading settings, reports, proposals | Each change at rules for login: with two emergency accounts, tried **before** |
| Rules in report mode | Switching on a rule for everybody, closing accounts |

A wrong rule locks out the whole company, including you. First report mode, then a group, then all.

## Steps

### 1. Ten numbers

People without a second factor. With one that can be tricked (SMS, code, push). Administrators, permanent. Accounts without login for 90 days. Guests. Apps with consent to mail or files. Service accounts with a password. Secrets older than a year. Exceptions in the rules. Emergency accounts, and last trial.

### 2. Login that cannot be tricked

Passkeys or security keys: bound to the real page, so a false one gets nothing. Order: administrators this month, then IT and accounting, then all. See [decisions](references/decisions.md).

### 3. Close the side doors

| | |
|---|---|
| Old protocols without a second factor | Off |
| Device code login | Off, except for named devices |
| Registering a second factor | Only from a known device, or in person |
| Consent to apps by each person | Off. By request |
| Reset by the help desk | Rule in step 6 |

An account is as strong as its **weakest** way in.

### 4. Access rules, few

1. All: strong login
2. Administrators: only passkey, only from managed devices, short sessions
3. Sensitive programs: managed device
4. Strange risk: close, or strong login anew
5. Not needed countries and protocols: closed
6. Exceptions: a group, with a name and an end date. Empty is the goal

### 5. Stolen sessions

The second factor does not help here: the session is already open. So: binding to the device where possible (token protection), short life for sensitive things, ending at once when something changes, and a rule for "one session, two places".

### 6. The human way in

Help desk: no reset by a call alone. Call back to the known number, or video with a known person, or the boss. Written, and **practised with a friendly attacker**.

### 7. Administrators

Own account, no mail, cloud only. Rights for hours. Two emergency accounts. Number: as small as possible. What can reset the password of an administrator, is an administrator.

### 8. Machines and agents

More than people. Each with an owner, purpose, few rights, no long secret. AI agents: own identity, **with** the person for whom they act, rights of that person at most, and a limit for dangerous things.

### 9. Coming and going

Comes from the personnel system. Who leaves: closed within an hour, sessions and tokens too, and everything that they own (apps, keys, flows) gets a new owner. Change of department: rights **away**, and not only new ones.

### 10. Prove it

With an own test account: try each side door from step 3. Each one refused? Friendly call to the help desk. An app asks for consent. A session copied to another computer, in the test tenant.

## Done when

- Administrators can only log in with something that cannot be tricked
- All trials from step 10 were refused, with date
- Exceptions: each has a name and an end
- Who left on Friday, could do nothing on Friday evening. Tried

## Common mistakes

- "100% MFA", and the second factor can be registered by phone.
- Passkey as an offer, and SMS still allowed beside it.
- Rules with "all users except ..." and 60 names.
- Service accounts in the group of exceptions.
- The emergency account was never tried.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Kinds of login, rules, rollout, machines, agents |
| [references/failures.md](references/failures.md) | How it is got around, and lockouts |
| [references/example.md](references/example.md) | A friendly call to the help desk |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

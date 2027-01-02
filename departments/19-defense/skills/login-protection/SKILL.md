---
name: login-protection
description: "Designs safe sign-in for the users of your own product: passkeys, passwords, second factor, sessions, recovery, guessing protection and login by other providers. Use when building or repairing login, sign-up, password reset, 'remember me', session timeouts, OAuth or OIDC in an app, credential stuffing, accounts taken over, or when someone wants to write their own login."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Login protection

People lose accounts in four ways: the password was stolen elsewhere, they typed it into a false page, the session was copied, or someone convinced the recovery. A good login closes all four, and still lets a tired person in on the first try. This skill is for the customers of your product. Logins of your own staff are in `identity-security`.

## When to use

- New login, sign-up, recovery, or "remember me"
- Accounts were taken over, or thousands of failed logins arrive
- Passkeys or a second factor should be added
- Login with Google, Microsoft or a company account
- How long may a session live?
- Not for who may see what after the login. That is `access-design`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Design, code in a branch, tests with invented accounts | Ending sessions or changing passwords of real people |
| Counting failed logins | A rule that locks out real customers |
| Comparing your rules with the official pages | Messages to customers |

Never ask for, read or write down a real password. Not for a test either.

## Steps

### 1. First ask whether you must build it

A maintained library of your framework, or a login service, has solved hundreds of details. Write your own only if no one else fits, and then only the parts around it. Comparison: [decisions](references/decisions.md).

### 2. Choose the ways in

Offer passkeys first. They cannot be typed into a false page. Keep passwords for those who need them, together with a second factor for accounts with money or personal data. Codes by text message are better than nothing, and the weakest of the second factors.

### 3. If there are passwords

| Rule | Reason |
|---|---|
| At least 15 characters if it is the only factor, at least 8 with a second one | Length helps more than special characters |
| At least 64 allowed, also spaces | Password managers and sentences |
| No demand for special characters, no regular change | Both lead to weaker passwords |
| Compare new ones with lists of known stolen passwords | Most takeovers use these |
| Store with Argon2id, at least 19 MiB, 2 rounds, 1 lane | Stolen tables are then hard to use |

The numbers come from NIST SP 800-63B-4 and OWASP, see [decisions](references/decisions.md).

### 4. Slow down guessing

Count failed tries for the **account** and for the source. Slow down instead of locking, otherwise a stranger can lock out your customers. A login from a new device or country may ask for more. The details are in `api-protection`.

### 5. Build sessions that end

A long random number in a cookie with `Secure`, `HttpOnly`, `SameSite`. A **new** number after each login. Two limits: without activity, and in total. A page where people see their devices and can end them. Password changed: all other sessions end.

### 6. Treat recovery as a login

It is the weakest door in most products. The link works once and for a short time. The answer is the same whether the address exists or not. The second factor stays on. The person gets a message that it happened. Support may not skip it because someone sounds nice.

### 7. Ask again for dangerous things

New mail address, new payout account, deleting, turning off the second factor: a fresh confirmation, and a message to the **old** address.

### 8. Prove it

Tests for each rule: wrong password 20 times, old session after the change, used link, link of someone else, unknown address. And one person who has lost their phone.

## Done when

- All ways in are on one list: login, recovery, other providers, app, support
- For each way it is clear what stops a stolen password
- Sessions end, and a user can end them
- The tests exist, and someone who lost a phone got back in

## Common mistakes

- Strong login, and a recovery with one question about a pet.
- "This address is not registered." It tells strangers who your customers are.
- Tokens in the storage of the browser, where every script can read them.
- A session number that stays the same after the login.
- Locking an account after five tries. Anyone can do that to anyone.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Library or service, factors, times, numbers with sources |
| [references/failures.md](references/failures.md) | Something is wrong with login, sessions or recovery |
| [references/example.md](references/example.md) | A wave of stolen passwords, and what helped |

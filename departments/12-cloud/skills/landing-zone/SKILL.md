---
name: landing-zone
description: "Builds the base of a cloud before the first application: accounts or subscriptions, organization, login, guardrails, network, logs, backup, cost limits and naming on AWS, Azure or Google Cloud. Use when a company starts in the cloud, when everything lives in one account, when teams need new accounts quickly, after an audit, or when asked for a landing zone, Control Tower, management groups, or organization policies."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Landing zone

A landing zone is the ground before the house. It answers five questions once, so that not every team answers them again: who may come in, what is forbidden, where are the logs, how do things talk to each other, and who pays. Later, it is ten times more work, because then somebody already lives there.

## When to use

- The first steps of a company in a cloud
- Everything is in one account, and nobody dares to delete anything
- New teams wait for weeks for an environment
- An audit asks for separation, logs, control
- For a single application on top of it, use `aws-architecture`, `azure-architecture` or `gcp-architecture`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading the organization, policies, logs | Changes at the top: organization, policies for all, login |
| Design, code, testing in a separate test organization or folder | Moving an account with something running in it |
| Policies in "report only" mode | Policies that refuse |

A policy at the top works **at once and everywhere**. First on a test folder, then on test environments, then production.

## Steps

### 1. How large must it be?

| Company | Build |
|---|---|
| Up to 10 people, one product | 3 accounts: base, test, production. Login by company account, budget alarm, logs. One day |
| 10 to 200, several teams | The steps below, as code. Two to six weeks |
| Larger, with strict rules | The ready-made way of the provider (Control Tower, Azure landing zone, Google blueprints) plus own additions |

Do not build for 500 accounts, if you have 6.

### 2. Separate by account

The account (AWS), subscription (Azure) or project (Google) is the strongest wall. So: one for each application **and** stage, and own ones for logs, security, network and shared things. Nothing runs in the management account. The tree is in [decisions](references/decisions.md).

### 3. Login

One directory of the company, second factor that cannot be tricked (passkey), rights through groups and for hours. No users inside the cloud with long keys. Two emergency accounts, tested, with an alarm. See `cloud-identity`.

### 4. Guardrails: few and hard

Ten rules that stop, and not two hundred that send mails:

1. Only the allowed regions
2. Nobody switches off the logs
3. Nobody leaves the organization
4. No public storage, if not in an account for it
5. No long keys for users
6. Encryption is on
7. No powerful root or owner login
8. Databases are not public
9. Backups of production cannot be deleted
10. Expensive machine types only on request

### 5. Logs

All administration logs of all accounts go to **one** account, where nobody can change them, for at least a year. The cloud writes them by itself, but often only for 90 days, and not all data accesses.

### 6. Network

Address plan for the whole (`ip-planning`), one place in the middle for connections to the house, private ways to the services. Applications do not see each other, if they do not need it. A small company needs no center at all.

### 7. Money

Budget and alarm for **each** account from the first day, to the owner of the account. Labels that are demanded: owner, application, stage, cost center.

### 8. An account in a day

A request as a file in git: name, owner, stage, data class, budget. Then a pipeline builds: account, login, network, logs, budget. Without this, people will go around you.

### 9. Prove it

As a normal developer, try: switch on a server in a forbidden region, make storage public, delete logs, make a user with a key. Four refusals. As an attacker with a stolen key of a test account: does he reach production?

## Done when

- The four attempts were refused, and the logs show them
- A new account takes below a day, without a ticket by hand
- Everything is in code, and a second person has built it again
- Each account has an owner, a budget, and an alarm that was tried

## Common mistakes

- One account for all, with rights by names of resources. It gets unreadable in a year.
- Production in the management account. Rules do not apply there.
- 200 policies from the internet, on the first day.
- A network center for three applications. It costs, and it is a single point for faults.
- The base team becomes the bottleneck, because everything goes by ticket.
- No way out: exceptions are not planned, so they happen secretly.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Tree, separation, names, center or not, tools |
| [references/providers.md](references/providers.md) | The same thing in AWS, Azure, Google |
| [references/failures.md](references/failures.md) | A rule blocks too much, moving old things in |
| [references/example.md](references/example.md) | From one account with 340 things to order |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

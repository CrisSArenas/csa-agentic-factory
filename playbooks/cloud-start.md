# Playbook: start in the cloud

**Result:** accounts, network, rights, cost and logs are in order before the first application moves in.

## Say this to begin

```
Use the cloud-start playbook. We are HOW MANY PEOPLE, and want to run WHAT.
Data: WHICH KIND, must stay in WHICH COUNTRY. Budget: HOW MUCH a month.
We already have WHICH CONTRACTS OR ACCOUNTS. Build nothing that costs money without my yes.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Why the cloud, and which one? | `cloud-lead` | Reasons and limits are written down |
| 2 | Structure of accounts | `landing-zone` | Production and tests are separated |
| 3 | People and machines sign in | `cloud-identity` | No shared accounts, second factor for all |
| 4 | Addresses and network | `ip-planning`, `network-design` | Nothing overlaps with the offices |
| 5 | Build it from files | `terraform-modules` | The same thing can be built twice |
| 6 | Logs into a safe account | `security-logging` | Nobody can delete them quietly |
| 7 | Budget and alarms for cost | `cloud-cost` | A made alarm has arrived |
| 8 | Look at it as an attacker would | `cloud-security-review` | Nothing serious is open |
| 9 | **Ask:** first application? | owner | A small one was chosen |
| 10 | Design and build it | `aws-architecture`, `azure-architecture` or `gcp-architecture` | It runs |
| 11 | Restore it in another place | `disaster-recovery` | Tried, with the time |

**Only one small website?** Then `edge-platforms` is enough, with steps 3 and 7.

**Ask the owner** before anything that costs money each month, and before the first real data goes there.

## How large must it be?

| You are | Build | Leave out |
|---|---|---|
| Up to 10 people, one product | Three accounts: base, test, production. One login for people, budget alarm, logs | Network center, 50 policies, own platform team |
| Several teams | The full table, as code | Rules that only send emails |
| Strict laws, many accounts | The ready-made way of the provider, plus your additions | Inventing it yourself |

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| Everything is in one account | It began as a trial | New accounts now, move one thing each month |
| A bill of 4,000 in the first week | No alarm, a large machine was forgotten | Budget and alarm come **before** the first machine |
| Keys on five laptops | The guide on the internet said so | Roles and federation: `cloud-identity` |
| Two networks have the same addresses | Each team took the example | `ip-planning`, before the first connection |
| Teams wait for weeks for an account | Everything goes through one person | A request in git, and a pipeline that builds it |
| Nobody dares to delete anything | No owner on things | Labels are demanded when something is made |

## The evening test

After step 8, try it as a normal developer: a machine in a forbidden region, a public bucket, deleting logs, a key for a user. Four times "refused" is a better proof than any document.

## What you have at the end

Separate accounts, people with one login and a strong second factor, logs no one can delete, a budget that rings, everything as code, and one small application that runs there. And you know how long it takes to build it again.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

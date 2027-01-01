---
name: cloud-identity
description: "Designs and repairs who may do what in AWS, Azure and Google Cloud: roles, policies, login, short credentials, federation, service identities and reviews. Use for AccessDenied or 403, writing an IAM policy, too wide rights, access keys in code, OIDC for GitHub Actions, managed identities, service account keys, cross-account access, emergency accounts, or an access review."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Cloud identity

In the cloud, the login **is** the wall. Who has the right identity needs no hole in a program. Two thoughts carry everything here: a key that lives for one hour can hardly be stolen, and a right that nobody uses is only good for attackers.

## When to use

- `AccessDenied`, 403, `AuthorizationFailed`, `PERMISSION_DENIED`
- Writing or reading a policy
- Keys in code, in pipelines, on laptops
- Access between accounts, for suppliers, for programs
- Review of rights, emergency accounts

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading policies, last use, logs, simulations | Giving rights, and taking them away in production |
| `python3 scripts/policy_check.py policy.json` | Deleting keys. First switch off, wait, then delete |
| | Anything at the login of all, or at emergency accounts |

Never repair a refusal with `*`. And never print a key or token.

## Steps

### 1. Who asks, for what, from where?

People, a program in the cloud, a program outside, a supplier. Each group has **one** right way:

| Who | How | Lives |
|---|---|---|
| People | Company login with passkey, then a role | Hours |
| Program in the cloud | Role, managed identity, attached service account | Minutes to hours, by itself |
| Pipeline (GitHub, GitLab) | OIDC federation | Minutes |
| Program in your house | Workload identity federation, IAM Roles Anywhere | Hours |
| Supplier | Role in your account, with an external ID | Hours |
| Something that can do nothing else | Key, with limits, rotation, end date | Exception |

### 2. Find the refusal

The error names four things: who, what action, on what, and mostly **which kind of policy** refused. Then ask in this order: is there a "no" anywhere? Is there a "yes" in every place that needs one? See [failures](references/failures.md).

### 3. Write a policy from the real use

1. Begin with a list of what the program does. Or let it run in test, and take the log as the base (Access Analyzer, Recommender).
2. Actions by name. Resources by name. Conditions.
3. Read, write, and **manage rights** are three different things. The last one is the most dangerous.
4. Check with the script, and with the checker of the provider.
5. Test both: what must work, what must be refused.

### 4. The dangerous rights

Some harmless-looking actions make somebody an administrator: passing a role (`iam:PassRole`) together with starting something, changing policies, acting as a service account (`iam.serviceAccounts.actAs`, token creator), writing role assignments in Azure, changing code of a function with a strong role. List in [decisions](references/decisions.md).

### 5. People get rights for hours

Reading always, changing on request, with a reason, and approval for the strongest. PIM, Identity Center with a tool for requests, PAM.

### 6. Trust, checked twice

Each role has two sides: what it may do, and **who may become it**. Look at the second side first. For OIDC: the condition must name the repository **and** the branch or environment. Without it, each repository of the world may come in.

### 7. Clean each month

Keys older than 90 days. Rights without use for 90 days. Identities without an owner. People who left. First off, then 30 days, then deleted.

### 8. Prove it

- The program works with the new policy, a complete day and a month end
- A wrong action is refused
- From another branch or repository: refused
- Alarm at use of the emergency account came

## Done when

- No long key without an exception with an end date
- Nobody is a permanent administrator of production
- Each strong right has an owner and a last use
- The four tests have results

## Common mistakes

- `"Action": "*"` "only for the test", three years ago.
- Groups of people with the same login.
- A key in an environment variable of the CI, with administrator rights.
- Taking rights away on a Friday, by a list from the last 30 days. The yearly job comes in December.
- `Principal: "*"` with a condition that nobody checked.
- Believing that "read only" is harmless. It reads secrets and customers too.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Something is refused, or works although it should not |
| [references/decisions.md](references/decisions.md) | Ways, dangerous rights, policies for each cloud |
| [references/example.md](references/example.md) | From one key in the CI to administrator, and closed |
| `scripts/policy_check.py` | Finds dangerous lines in an AWS policy. Reads one file |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

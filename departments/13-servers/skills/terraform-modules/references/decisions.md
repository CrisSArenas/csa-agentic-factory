# Terraform decisions

## Terraform, OpenTofu or something else?

| | Know | Take it when |
|---|---|---|
| Terraform | License BUSL since version 1.6: free to use, not for a competing product. Newest functions with the cloud of the maker | You have it, and the license is fine |
| OpenTofu | Open (MPL), from the Linux Foundation. Encryption of the state is built in | You want an open license, or encrypted state everywhere |
| Pulumi, CDK | Real programming languages | Developers build infrastructure, and like tests in their language |
| CloudFormation, Bicep | Only one cloud, the state is managed by the cloud | One cloud, small team |

Both languages are still almost the same, and they move apart. Decide for one, and write it down.

## How do I split the state?

| Question | If different, then another state |
|---|---|
| Who changes it? | Team |
| How often? | The network once a quarter, programs each day |
| How bad is a mistake? | Data apart from everything |
| Region, environment | Always |

Signs that it is too large: the plan needs more than 2 to 3 minutes, people wait for each other, or a small change shows 40 other lines.

How do they know each other? Through names and tags that are looked up (`data`), or a small store of values (SSM Parameter Store). `terraform_remote_state` works too, but the reader can then read the **complete** other state, with its secrets.

## Environments

| Way | |
|---|---|
| **A folder for each environment, the same modules** | The normal case. You see what is different |
| The same folder, another file with values | Good, if they are really the same |
| Workspaces | For short copies. Not for production next to test: one wrong command, and you are in the wrong one |

Production uses a **fixed version** of the module, and test the newer one.

## When do I write a module?

When the same **group** of things with your rules is needed a third time. It should take decisions away: "a database as we do it", with 6 variables. Not: everything that the provider can do, with 60.

| | Good module |
|---|---|
| Variables | Few. Names from the view of the user |
| Defaults | Safe: encrypted, private, protected against deletion |
| Providers | Not configured inside. The caller gives them |
| Version | Tag, and a list of changes |
| Foreign ones from the registry | Look at the code, fix the version, and ask if you need all of it |

## Where does apply run?

| Way | For |
|---|---|
| Pipeline of your git platform | Good start. Plan as a comment, apply after the merge with a yes |
| A special service (HCP Terraform, Spacelift, env0, Atlantis and others) | Many teams, rules, drift, queue |
| Laptop | Learning, test account |

Rights: the pipeline gets a short identity through OIDC, without a stored key. **Two** roles: plan may only read, apply may write, and only from the main branch. Note: whoever may run a plan with their own code can run programs in it. So no plan with secrets for pull requests of strangers.

## Rules as code

Few, and with a reason: no public storage, encryption on, tags, no deletion of data without a label. With OPA/Conftest, Sentinel, or the script of this skill. Reporting first, then stopping.

## Terraform for what, and not for what?

| | |
|---|---|
| Yes | Network, clusters, databases, rights, DNS, monitoring |
| Better something else | Programs in Kubernetes (GitOps), content of servers (Ansible), content of databases (migrations), things that change each minute |

`provisioner` with scripts is the last way, and mostly a sign that one of the others is right.

## Checked

Checked on 2027-01-01: [state in S3 and its lock](https://developer.hashicorp.com/terraform/language/backend/s3), [secrets in the state](https://developer.hashicorp.com/terraform/language/manage-sensitive-data), [moved blocks](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring), [tests](https://developer.hashicorp.com/terraform/language/tests), [encrypted state in OpenTofu](https://opentofu.org/docs/language/state/encryption/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

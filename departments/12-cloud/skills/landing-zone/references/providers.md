# The same thing with three providers

## Words

| Thing | AWS | Azure | Google Cloud |
|---|---|---|---|
| The top | Organization | Tenant (Entra ID), management groups | Organization |
| Folder | Organizational unit (OU) | Management group | Folder |
| The wall | Account | Subscription | Project |
| Group inside | | Resource group | |
| Hard rule | SCP, RCP, declarative policies | Azure Policy with `deny` | Organization policy, deny policy |
| Login of people | IAM Identity Center | Entra ID with PIM | Cloud Identity, Workspace, with PAM |
| Identity of a program | Role | Managed identity | Service account |
| Administration log | CloudTrail | Activity log, Entra logs | Cloud Audit Logs |
| State of all things | AWS Config | Resource Graph, Policy | Cloud Asset Inventory |
| Ready-made base | Control Tower | Azure landing zone | Foundation blueprint |

## AWS

- **Nothing runs in the management account.** SCPs do not apply there. Give the administration of security services to another account (delegated administrator).
- Switch on the central management of root access. Then member accounts need no root password at all.
- SCPs give no rights. They only take away. RCPs do the same from the side of the resource, for some services: "my storage only for identities of my organization".
- IAM Identity Center for people. IAM users only if a program can do nothing else.
- CloudTrail for the whole organization, into the log account, with a lock on the storage.
- Block public access for S3 on the level of the account.
- Control Tower makes all this in hours. Additions with Account Factory for Terraform or your own code.

## Azure

- One tenant, and management groups below. Policies go down by inheritance, and **rights too**. So nobody gets `Owner` at the top.
- PIM: rights for hours, with a reason, and approval for the strongest.
- Login with a second factor is enforced by Microsoft, since October 2025 also for changes through CLI, PowerShell and code. So user accounts in pipelines no longer work. Use workload identities.
- New networks are made with private subnets (API versions after 31 March 2026). Machines then have no way out by themselves. Plan a NAT gateway.
- Policies: first `audit`, then `deny`. `deployIfNotExists` needs an identity with rights, so look at which.
- The bill depends on the kind of contract. The structure of billing is another tree.

## Google Cloud

- Organizations made since 3 May 2024 begin with a safer base: among other things, no keys for service accounts. For older ones, switch these rules on.
- Shared VPC: one project owns the network, others use it. Network and applications have separate rights.
- Rights go down through the tree. A right on a folder cannot be taken away below, except with a deny policy.
- The default network and the default service account with `Editor`: switch both off by policy.
- VPC Service Controls: a fence around services with data, so that copying to the outside is refused. Strong, and much work. First in trial mode.
- Each project has its own limits and its own switched-on APIs.

## For all three

| | |
|---|---|
| Emergency accounts | Two, outside of the normal login, hardware keys, in two places, alarm at use, tried each half year |
| Labels | Demanded at creation, otherwise nobody sets them |
| Deleting an account | Takes 30 to 90 days until it is final. Good for mistakes, bad for hurry |
| Limits of the provider | Look at them before the first large day. Raising takes days |

## Checked

Checked on 2027-01-01: [AWS: accounts and folders](https://docs.aws.amazon.com/whitepapers/latest/organizing-your-aws-environment/recommended-ous-and-accounts.html), [AWS: organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices.html), [SCP](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html), [RCP](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html), [root access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html), [Azure landing zone](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/), [Azure: second factor](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication), [Azure: way out](https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/default-outbound-access), [Google: landing zones](https://cloud.google.com/architecture/landing-zones), [Google: safe from the start](https://cloud.google.com/resource-manager/docs/secure-by-default-organizations).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

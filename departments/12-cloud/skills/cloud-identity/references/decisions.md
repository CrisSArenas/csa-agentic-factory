# Identity decisions

## Actions that are more than they look

Who has one of these can mostly make himself stronger.

| Cloud | Action | Why |
|---|---|---|
| AWS | `iam:PassRole` with `*`, plus starting a machine, function or job | Starts something with a stronger role |
| AWS | `iam:CreatePolicyVersion`, `PutRolePolicy`, `AttachRolePolicy`, `UpdateAssumeRolePolicy` | Writes his own rights |
| AWS | `iam:CreateAccessKey`, `CreateLoginProfile` for others | Becomes another person |
| AWS | `lambda:UpdateFunctionCode`, `ssm:SendCommand`, `cloudformation:*` | Uses the role of the function or machine |
| AWS | `kms:PutKeyPolicy`, `s3:PutBucketPolicy`, `secretsmanager:GetSecretValue` with `*` | Opens data |
| Azure | `Owner`, `User Access Administrator`, `Microsoft.Authorization/roleAssignments/write` | Gives himself everything |
| Azure | `Contributor` on things with a strong managed identity. `runCommand` on machines | Uses its identity |
| Azure | Application Administrator in Entra | Gives a new secret to a strong application |
| Google | `roles/editor`, `roles/owner` | Almost everything |
| Google | `iam.serviceAccounts.actAs`, `getAccessToken`, `serviceAccountKeys.create` | Becomes the service account |
| Google | `setIamPolicy` on anything above | Gives rights |
| Google | `cloudbuild.builds.create` | Runs as the account of the build |

## Ready-made role, or own?

| | |
|---|---|
| Ready-made of the provider | Good for reading, and for the start. Mostly for **all** resources, and it grows with new services |
| Own | For programs in production. Written from the real use |
| Conditions on ready-made ones | A good middle: only these resources, only with this label, only from this network |

Azure: a ready-made role with a **small scope** (one resource) is mostly enough. Google: ready-made roles for single services, and never the three basic ones.

## By labels?

"May do everything with things that have `team=shop`." Scales well. But: who may set the label can take the thing. Protect changing labels too. Not all services know this.

## Limits for those who give rights

Teams should make roles for their programs by themselves. A boundary (AWS permissions boundary) makes it safe: "you may make roles, but none that can do more than this".

## Who may come in, for a pipeline

```json
"Condition": {
  "StringEquals": {
    "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
    "token.actions.githubusercontent.com:sub": "repo:corp/shop:environment:production"
  }
}
```

Two roles: reading (plan) for pull requests, writing only for the protected environment with an approval. No `StringLike` with `repo:corp/*`.

## Supplier

A role in **your** account, trust to his account, with an `ExternalId` that the supplier makes and that is different for each customer. Why: otherwise, another customer of his could tell him your role. Reading only, if possible. End date of the contract = end date of the role.

## Is it worth removing the last key?

Yes. But begin with the worst: keys with rights to manage, without use, without an owner, in CI, older than a year. A list with the last use takes an hour.

For keys that must stay: only from fixed addresses, only for one action, rotated by a machine, alarm at use from elsewhere.

## Emergency accounts

Two. Not through the company login, because that may be down. Strong, excluded from rules that could lock them out, and **watched**. Hardware keys in two safes. Tried each half year by another person. Each use is an alarm to several people.

## Access review that is not theater

A list with 4,000 lines that a boss confirms with one click is worth nothing. Better: each quarter, only what is **strange**. Not used for 90 days, strong, new since last time, without an owner. That are 30 lines, and each one gets a real answer.

## Checked

Checked on 2027-01-01: [good habits for AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), [how AWS decides](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html), [finding a refusal](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_access-denied.html), [Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html), [managed identities](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview), [PIM](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure), [good habits for Azure roles](https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices), [keys of service accounts](https://cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys), [federation in Google Cloud](https://cloud.google.com/iam/docs/workload-identity-federation), [deny policies](https://cloud.google.com/iam/docs/deny-overview), [OIDC in GitHub Actions](https://docs.github.com/en/actions/concepts/security/openid-connect).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

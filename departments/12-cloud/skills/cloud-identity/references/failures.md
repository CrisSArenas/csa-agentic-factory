# Identity failures: sign, cause, proof, repair

## A. AWS: AccessDenied

Read the sentence to the end. It often says it: `because no identity-based policy allows ...`, or `with an explicit deny in a service control policy`.

Is there a **no** anywhere? One is enough, in all kinds.
Then: does everybody who must say **yes** say it?

| Kind | Who | Needed |
|---|---|---|
| SCP, RCP | Organization | Must not forbid, and must include it |
| Policy of the role | You | Yes |
| Policy of the thing (bucket, key, queue) | Its owner | Within the account, one of both is mostly enough. **From another account: both** |
| Boundary | You | If there is one: must include it |
| Policy of the session | Whoever took the role | The same |
| Endpoint of the network | Network | Must include it |
| KMS key | Its own policy | Is almost always forgotten |

Typical cases:

- S3 works for some files: they are encrypted with another key. `kms:Decrypt` is missing.
- `ListBucket` needs the bucket (`arn:...:b`), `GetObject` needs the contents (`arn:...:b/*`).
- `AssumeRole` is refused: the trust side. Who is allowed there?
- It is the wrong identity: `aws sts get-caller-identity`. Very often, it is this.
- A new role is not known everywhere for some seconds.

Find it in CloudTrail: `errorCode`, `userIdentity`, `requestParameters`. An encoded message: `aws sts decode-authorization-message`.

## B. Azure: AuthorizationFailed

- The error names action and scope. Who has what there: `az role assignment list --scope ... --include-inherited`.
- **Two** kinds: management and data. `Contributor` may delete the storage account, and not read a file in it with its login. For that it needs `Storage Blob Data Reader`.
- Entra roles (users, apps) and Azure roles (resources) are two systems.
- New assignment: up to 10 minutes. With managed identities, tokens live longer. In groups up to a day.
- PIM: the role is assigned, and not **activated**.
- Policy refuses: then it says `RequestDisallowedByPolicy`, and not authorization.
- Conditional access stops the login: look into the sign-in logs of Entra, at the tab for it.

## C. Google Cloud: PERMISSION_DENIED

- `The caller does not have permission`: which identity? `gcloud auth list`, or in the log `principalEmail`.
- API is not switched on in this project. The text says it, with a link.
- Policy troubleshooter: who, which right, which resource. It also shows deny policies.
- Rights come from above: folder, organization. And deny policies are checked **before** the allowing ones.
- Starting something with a service account needs `iam.serviceAccounts.actAs`.
- Organization policy: `constraints/...` in the text.
- VPC Service Controls: `Request is prohibited by organization's policy`, with a number that you can look up.

## D. OIDC from a pipeline

| Sign | Cause |
|---|---|
| `Not authorized to perform sts:AssumeRoleWithWebIdentity` | The `sub` does not fit. Print the claims of the token (not the token), and compare. Environments change the `sub` |
| No token | `permissions: id-token: write` is missing |
| Works from a pull request of a stranger | The condition is too wide (`repo:org/*`). Close it **today** |

## E. It works, and should not

1. Over which way? Simulator, or the log: which role, which session.
2. Groups inside of groups. Rights from above. `AllUsers`, `allAuthenticatedUsers`, `Everyone`.
3. A thing with its own policy: bucket, queue, key, function.
4. Old sessions: taking away a right does not end a session everywhere at once. In AWS: "revoke active sessions" of the role.

## F. A key was published

1. Switch off at once. Do not first ask who uses it.
2. What has it done since then? Log: all regions, all actions. New users, new keys, new machines, changed policies?
3. New things that it made are also his doors.
4. `security-incident`. Removing it from git helps nobody, because it was copied in minutes.
5. Then replace it with a short identity, and not with a new key.

## G. Locked out

Login of the company is down, or a rule was wrong: emergency account. Cannot be found? Then the support of the provider, with documents of the company. It takes days. So: try the emergency account **today**.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# The questions that matter

Each one with: yes, no, not looked at. Commands only read.

## From outside

1. Storage open for all? Account-wide block on?
2. Databases with a public address?
3. Administration (22, 3389, consoles, Kubernetes API) open to the world?
4. Snapshots, images shared with all or with strangers?
5. Functions, APIs, containers without login, on purpose?
6. Names that lead to things that no longer exist?
7. Registry public?

## Identities

8. Root or global administrators: how many, which second factor, last use?
9. People with long keys?
10. Oldest key, without use for 90 days?
11. Who may change rights, pass on roles, act as others?
12. Trust to foreign accounts: whose are they, with an external id?
13. Trust to pipelines: which repository, which branch?
14. Default service accounts with wide rights?
15. Permanent rights for production?
16. Emergency access: tried?

## Data

17. Which storage has personal data? Does somebody know?
18. Versions, lock, protection against deletion?
19. Backup in another account?
20. Secrets in a store, or in settings?
21. Keys: who may use and delete them?

## Machines, containers, functions

22. Metadata service only in the safe version (IMDSv2 and equal)?
23. Roles of machines: small?
24. Age of images, updates?
25. Kubernetes: who is administrator, pods with host rights, network policies, identity for pods?
26. Public addresses on machines: needed?

## Network

27. Rules with "all ports, all addresses"?
28. Is production apart from test?
29. Outgoing: may a database talk with the internet?
30. Ways to the office and to partners: who may do what?

## Logs

31. Administration logged in **all** regions and accounts, to another account?
32. Accesses to sensitive data?
33. Can somebody from here delete them?
34. Threat detection of the cloud on (GuardDuty, Defender, Security Command Center)?
35. Who gets the alarm, when was the last one answered?

## Build and change

36. What may the pipeline do? Can a pull request start it with secrets?
37. State of Terraform: who reads it?
38. Is there protection at the top (organization policies)?

## Money and life

39. Budget alarm, by account?
40. Accounts, projects, subscriptions without an owner?

## Examples for asking

```
aws s3control get-public-access-block --account-id ID
aws ec2 describe-snapshots --restorable-by-user-ids all --owner-ids self
aws iam generate-credential-report; aws iam get-credential-report --query Content --output text | base64 -d
az graph query -q "resources | where type =~ 'microsoft.storage/storageaccounts' | where properties.allowBlobPublicAccess == true | project name, subscriptionId"
gcloud asset search-all-iam-policies --scope=organizations/ORG --query='policy:(allUsers OR allAuthenticatedUsers)'
```

## Checked

Checked on 2027-01-01: [Prowler](https://docs.prowler.com/), [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks), [CIS Controls 8.1](https://www.cisecurity.org/controls/v8-1).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

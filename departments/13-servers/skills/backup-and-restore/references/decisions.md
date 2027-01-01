# Backup decisions

## How do I talk about RPO and RTO?

Do not ask: "What do you need?" The answer is "everything, at once". Show a menu:

| | Lost at most | Back after | For example, each month |
|---|---|---|---|
| A | 5 minutes | 1 hour | 2,400 |
| B | 1 hour | 8 hours | 700 |
| C | 24 hours | 2 days | 120 |

(Made-up prices.) Then: "What does one hour without it cost you?" Most things become C, and that is right. The money goes to the few A.

Then the order. Typical: network and names, the directory, storage of secrets, databases, core programs, the rest. Many plans forget that the first three are needed by **all others**.

## Which kind of copy for what?

| Against | Helps | Does not help |
|---|---|---|
| Broken disk | RAID | Everything else |
| Broken machine | Replication, cluster | Deletion, attack |
| Wrong deletion, one hour ago | Snapshots | Fire, administrator rights stolen |
| Fire, loss of a region | Copy in another place | Attack, if it is connected |
| **Attack** | Locked copy, other account | |
| The provider closes your account | Copy at another one | |

## Which lock?

| | Know |
|---|---|
| Object lock, **compliance** | Nobody can delete before the time, not even the owner of the account. So first with one day, then with the real time. A mistake costs money until the end |
| Object lock, governance | People with a special right can. Protects against mistakes, and less against attackers |
| Rights "only add" | Good first step. Look at the tool: some need to delete for cleaning up |
| Hardened Linux storage with a time lock | For your own house. Nobody has SSH to it |
| Tape or disk in a cupboard | Simple, slow, unbeatable |

## Which tool?

| | For |
|---|---|
| restic, Borg, Kopia | Linux servers, files. Encrypted, only differences. restic and Kopia write directly to object storage |
| Veeam, Commvault, Rubrik, Proxmox Backup Server and others | Virtual machines, many kinds of systems, one view |
| AWS Backup, Azure Backup, Google Backup | Within this cloud. With a vault in **another** account |
| Velero, Kasten | Kubernetes: objects and volumes |
| Of the database | Databases |
| A special service | Microsoft 365, Google Workspace, Salesforce, GitHub |

Cleaning up with restic: `forget` only removes the entry, `prune` frees the space. This needs the right to delete. So it runs **from another machine**, and not from the server.

## Cloud services: who protects what?

| Service | The provider protects | You must protect |
|---|---|---|
| Object storage | Against broken disks | Deletion: versions, lock, copy |
| Managed database | Backups, as long as you want. **Often deleted with the instance** | Copy into another account |
| Microsoft 365, Google Workspace | Bin for some weeks | Everything after that, and accounts of people who left |
| GitHub, GitLab | Their systems | Code is at each developer. Issues and settings are not |
| SaaS | Ask | Regular export |

## What does it cost?

```
space = full + (change each day x days) , after compression
```

Example: 10 TB, 2% change each day, 90 days: 10 + 0.2 x 90 = 28 TB. Compressed by a third: about 19 TB.

And the **way back**: getting it out of the cloud costs money for each GB, and cold storage needs up to two days before you can read. So never the first copy there.

## How quickly can I bring it back?

```
time = size / real speed + start + checks
```

1 Gbit/s are in reality about 100 MB/s. 10 TB: 100,000 seconds, or **28 hours**. Millions of small files are ten times slower. If that is above the RTO, no better tool helps, but: copy nearby, start directly from the backup, or the most important 5% first.

## Checked

Checked on 2027-01-01: [locks in S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html), [cleaning up with restic](https://restic.readthedocs.io/en/stable/060_forget.html), [guide against ransomware (CISA)](https://www.cisa.gov/stopransomware/ransomware-guide), [planning for emergencies (NIST SP 800-34)](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

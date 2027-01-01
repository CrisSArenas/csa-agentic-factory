# Getting it back

## What exactly is lost?

| Lost | Way | Time, roughly |
|---|---|---|
| An account, a group | Recycle bin | Minutes |
| A folder with 400 accounts | Recycle bin, parents first | An hour |
| A wrong change of many objects | Export from before, or an authoritative restore | Hours |
| A group policy | Backup of the policy | Minutes |
| One controller | Build a new one. **No restore** | An hour or two |
| The special roles, the owner is dead | Seize them at another one | Minutes |
| Everything, or an attacker had the domain | Recovery of the forest | Days |

## Before it happens

- **Recycle bin on.** It is off by default, and cannot be switched off again. That is fine.
- Backup of the **system state** of two controllers, each day. One copy outside of the domain, offline or unchangeable.
- Password for the restore mode (DSRM) of each controller: known, and tested. Windows LAPS can manage it.
- Each policy and the DNS zones exported each day.
- The guide, **printed**. With telephone numbers.

## A deleted account

```powershell
Get-ADObject -Filter 'isDeleted -eq $true -and samAccountName -eq "jdoe"' -IncludeDeletedObjects -Properties lastKnownParent
Restore-ADObject -Identity GUID        # needs a yes
```

It comes back with its groups and its number (SID). A **new** account with the same name is another person for all permissions. So never create it again in a hurry.

## A dead controller

1. Did it hold special roles? `netdom query fsmo`. Move them, or seize them, if it will **never** come back.
2. Delete its object. Look at DNS, sites, replication partners.
3. New machine, same role, other name if possible.
4. Programs that had its name or address written down: look into the log of refused connections.

A controller whose roles were seized must never be switched on again.

## The forest

When? Nobody can log in anywhere, the schema is damaged, or an attacker had the highest rights. This decision is made by the management together with the people for security. In the last case, first find out **since when** he was inside. A backup from yesterday brings him back.

The way, in short. The guide of Microsoft has all details:

1. **All** controllers off the network. All.
2. Choose one controller for each domain, with a backup that is certainly clean. Begin with the root domain.
3. Restore it in an isolated network, with SYSVOL as the authoritative one.
4. Seize the special roles. Remove all other controllers from the directory. Raise the pool of RIDs, so that no number is given twice.
5. Change: password of the computer account twice, `krbtgt` twice, passwords of trusts, and of all powerful accounts.
6. Check health. Only then connect it, and build **new** controllers from it.
7. All other passwords. Services. Certificates, if the authority was reachable for him.
8. Connect the cloud again at the end, after a look at who was synchronized.

## Practise

Once a year, on separate hardware, with the printed guide, by people who have not done it before. Measure: until the first login works, until ten servers work, until a person can work.

Write down what was missing. The first time, it is mostly: the DSRM password, the key of the backup, a switch, and the license of the backup program, which wanted to ask the domain.

## Checked

Checked on 2027-01-01: [recovery guide for the forest](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-guide), [recycle bin](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/active-directory-recycle-bin). The times are our own estimates.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

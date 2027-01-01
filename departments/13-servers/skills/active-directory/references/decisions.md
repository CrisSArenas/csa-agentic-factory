# Active Directory decisions

## One domain, or several?

One forest with one domain, in almost all cases. Country, department and size are folders (OU), and not domains. A domain is **not** a wall: an administrator of one can reach the others in the forest. The wall is the forest.

A second forest makes sense for: companies that will be sold, and a very protected environment for administration. Both cost much.

## How many controllers, and where?

| Situation | Controllers |
|---|---|
| Smallest | 2, on different hosts, with different power |
| Each large site | 1 or 2, if the line to the next is bad. Otherwise none |
| A site without a safe room | Read-only controller, or better none |
| Cloud | 2 in the zones of the region, if many servers there need the directory |

Small virtual machines with Core, only for this role. Not also a file server or a print server. `ntds.dit` completely in the memory, if possible.

## Folders by what?

By **administration and policies**, and not by the chart of the company. The chart changes each year. Example: `Computers/Standard`, `Computers/Kiosk`, `Servers/Web`, `Accounts/People`, `Accounts/Services`, `Admin/Level0`.

## Groups

```
person -> group of a role (G-Accounting) -> group of a resource (R-Share-Budget-Modify) -> right
```

Names that say what they give. Each resource group has an owner. Nobody gets a right alone. This sounds like much work, and it is the only way to answer "who can read this?" after five years.

## Group policies

- Few, with a clear purpose: `C-Firewall-Servers`, `U-Browser-Settings`. One with 400 settings cannot be understood.
- Test folder first. Export all policies into git, once a day.
- Security settings: take the baselines of Microsoft as the start, and compare.

## Hybrid: how do both directories work together?

| Way | Good | Bad |
|---|---|---|
| **Synchronization of password hashes** | Login in the cloud works also if your house burns. Finds stolen passwords | A hash of the hash is in the cloud. For most, that is fine |
| Pass-through | The check stays inside | If it is down, nobody logs in to the cloud |
| Federation (AD FS) | Very special rules | A server farm that attackers love. Move away from it |

The server that synchronizes belongs to level 0. Administrators of the cloud are accounts **only** in the cloud, and never synchronized ones. And the other way round. Otherwise, one side falls with the other.

## Do we still need it?

| You have | Then |
|---|---|
| New company, all in the cloud, laptops | No. Entra ID and device management from the start |
| Old programs with Kerberos or LDAP, file servers, factories | Yes, still. But it can shrink: first the laptops directly into the cloud, then the files, then the programs |
| "We migrate everything in six months" | No. Count the programs that need LDAP. Each one is a small project |

## Privileged rights

| Step | Effect |
|---|---|
| Own accounts for administration, without mail | High |
| Separate levels, enforced by policy ("deny log on") | Very high |
| Clean computers only for level 0 | Very high |
| Rights for some hours, with a reason | High |
| Two emergency accounts, long passwords in a safe, alert at use | Must exist |

## Protocols to end

NTLMv1 and LM: now. SMB1: now. LDAP without signing: after measuring (event 2889 shows who uses it). RC4 for Kerberos: after measuring. NTLM completely: a longer project. Microsoft calls it outdated, so new programs must not depend on it.

**Always:** measure for 30 days, repair the users of the old way, then close.

## Checked

Checked on 2027-01-01: [the five special roles](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles), [replication faults](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/diagnose-replication-failures), [model for privileged access](https://learn.microsoft.com/en-us/security/privileged-access-workstations/privileged-access-access-model), [Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview), [NTLM](https://learn.microsoft.com/en-us/windows-server/security/kerberos/ntlm-overview), [what is new in Windows Server 2025](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-windows-server-2025).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

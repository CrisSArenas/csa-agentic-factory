---
name: active-directory
description: "Designs, cleans, protects and repairs Active Directory: domain controllers, replication, group policies, accounts, privileged access, hybrid identity and forest recovery. Use for login problems, locked accounts, group policies that do not apply, replication errors, domain controller moves, too many domain admins, krbtgt, LAPS, tiering, or before a migration to Entra ID."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Active Directory

Whoever controls the directory controls every Windows computer, and mostly the cloud too. That is why attackers go there first. And it is patient: it runs for twenty years, collects everything, and nobody dares to touch it. So two tasks never end: keep it healthy, and keep the circle of the powerful very small.

## When to use

- Logins fail, accounts are locked, policies do not apply
- Replication, time, DNS, moving or replacing domain controllers
- Too many administrators, old accounts, an audit
- Connection with Entra ID
- Planning or practising a recovery
- Signs of an attacker: save the facts, and use `security-incident`

## Safety first

| Free to do | Needs a yes, and mostly a second person |
|---|---|
| `dcdiag`, `repadmin`, `gpresult`, reading objects | Any change on domain controllers, default policies, the schema, trusts |
| Reports about accounts and groups | Deleting accounts. First switch off, and wait 30 days |
| | Raising the functional level, removing a domain controller by force |

**Never restore a domain controller from a snapshot or an old image while others are running.** Build a new one. Before a change of the schema: a tested backup of two controllers.

## Steps

### 1. Is it healthy?

```powershell
dcdiag /e /q                      # only errors, all controllers
repadmin /replsummary             # who has not replicated, since when?
netdom query fsmo                 # who has the five special roles?
w32tm /monitor                    # does the time fit?
```

Nothing in the first two lines is a good answer. A controller that has not replicated for longer than the lifetime of deleted objects (180 days by default) must **not** come back. Remove it, and clean its remains.

### 2. DNS and time first

Nine of ten problems with logins are names or clocks. That share is a rule of thumb. Clients ask only inner DNS servers, never a public one as the second. Clocks may differ by 5 minutes at most. Only the controller with the PDC role gets its time from outside.

### 3. Who is powerful?

Members of `Domain Admins`, `Enterprise Admins`, `Administrators`, `Account Operators`, `Backup Operators`, `Group Policy Creator Owners`. And, more important, the hidden ones: who may change these groups, reset passwords, link policies to the controllers, or manage the host on which a controller runs? Tools that draw these ways (BloodHound for your **own** domain, PingCastle, Purple Knight) find more than reading does.

Goal: below five permanent domain administrators, and better zero, with rights for hours.

### 4. Separate the levels

| Level | Contains | Its administrators log in |
|---|---|---|
| 0 | Domain controllers, Entra Connect, certificate authority, backup of these, their hosts | **Only** on level 0, from a clean computer |
| 1 | Servers | Only on servers |
| 2 | Computers of people | Only there |

Why: whoever logs in leaves traces of the login in the memory. If a domain administrator helps at an infected laptop, the domain is gone.

### 5. Clean

- Accounts of people without login for 90 days: off, and after 30 more days deleted
- Passwords of services that are ten years old: to gMSA
- Computers that are gone
- Policies without links, and those that nobody can explain

### 6. Protect

Windows LAPS on all computers. `Protected Users` for administrators. No NTLMv1, signing for LDAP and SMB. Logs of the controllers go at once to another place. Change the password of `krbtgt` **twice**, with at least 10 hours between, once a year and after each attack. Change the protocols only after you have measured who still uses the old ones.

### 7. Practise the recovery

Once a year, in an isolated network: restore the forest from a backup. Read the guide of Microsoft **before** it burns. Is the backup on a machine that is a member of this domain? Then it is gone together with it.

## Done when

- The health check is empty, and runs each day by itself
- The list of the powerful is short, each name has a reason, and an alert comes for each change
- Each local administrator has another password
- The recovery was practised, and the time is known

## Common mistakes

- Everybody in IT is a domain administrator.
- The administrator account reads mail.
- One domain controller, or two on the same host.
- Changing the "Default Domain Policy" for everything. Make new ones.
- A public DNS server as a second entry "to be safe".
- The password of `krbtgt` is as old as the domain.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Login, lockout, policy, replication, DNS |
| [references/decisions.md](references/decisions.md) | Structure, controllers, groups, hybrid, leaving AD |
| [references/recovery.md](references/recovery.md) | Deleted objects, a dead controller, the complete forest |
| [references/example.md](references/example.md) | From 41 domain administrators to 3 |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

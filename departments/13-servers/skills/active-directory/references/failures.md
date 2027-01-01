# Active Directory failures: sign, cause, proof, repair

## A. Login

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| "No logon servers available" | The computer does not find a controller: DNS, network, VPN | `nltest /dsgetdc:DOMAIN`, `Resolve-DnsName _ldap._tcp.dc._msdcs.DOMAIN -Type SRV` | Inner DNS servers |
| "The trust relationship ... failed" | The password of the **computer** does not fit, often after an old snapshot | `Test-ComputerSecureChannel` | `Test-ComputerSecureChannel -Repair -Credential ...`. No need to leave the domain |
| Works with the address, and not with the name | Kerberos: the name of the service (SPN) is missing or there twice | `setspn -X` finds doubles | Register at the right account |
| Time | Clock more than 5 minutes off | `w32tm /stripchart /computer:DC` | Repair the source |
| Old password still works, new one not yet | Replication | `repadmin /showobjmeta` | See C |
| Slow, minutes | Wrong site: the computer asks a controller far away. Or a policy waits for a dead server | `nltest /dsgetsite` | Enter the network in "Sites and Services" |

## B. Account locked again and again

1. Which **computer** sends the wrong password? On the PDC: event 4740. The field "Caller Computer Name" says it.
2. There: stored passwords, mapped drives, scheduled tasks, services, a phone with old mail settings, a remote session that is still open.
3. The name is empty or strange? Mostly a VPN, Wi-Fi or mail server that passes logins on. Look into **its** log.
4. Many accounts at once: somebody tries passwords. `soc-lead`.

Unlocking alone helps for ten minutes.

## C. Replication

```powershell
repadmin /showrepl * /csv | ConvertFrom-Csv | Where-Object { [int]$_.'Number of Failures' -gt 0 } |
  Select-Object 'Source DSA','Destination DSA','Last Failure Status','Last Success Time'
```

| Code | Meaning | Look at |
|---|---|---|
| 8524 | Name of the partner cannot be resolved | DNS of the controllers. The CNAME in `_msdcs` |
| 1722 | RPC server unavailable | Firewall: 135, and the high ports |
| 5 | Access denied | Time. Or the password of the controller |
| 8453 | Rights | After a by-hand change |
| 8614 | Too long without contact | **Do not** force it. Remove this controller, and build a new one |
| 8606 | Lingering objects: things that were deleted long ago exist there | `repadmin /removelingeringobjects ... /advisory_mode` first |

Two controllers show each other as DNS server, and not only themselves.

## D. Group policy does not apply

On the computer: `gpresult /h report.html /scope computer` (and `user`). It names applied and refused ones, **with the reason**.

| Reason | Repair |
|---|---|
| Not linked where the object lies | User setting for a folder with computers? Then the user lies somewhere else. Or loopback |
| Filter by group | The **computer** needs the right to read too, and not only the user |
| WMI filter is false | Test the question by hand |
| Overwritten | The last one wins: local, site, domain, folder. And "enforced" turns it around |
| The files are missing in `SYSVOL` | Replication of SYSVOL: `dfsrdiag pollad`, event log DFS Replication |
| Applied, and no effect | It needs a new login or a restart |

## E. A controller is ill

- It does not offer itself: are `SYSVOL` and `NETLOGON` shared? If not, SYSVOL has not finished its first copy.
- The database grows or has errors: log "Directory Service". Do not repair it. Build a new controller, and take the old one away cleanly.
- The role PDC was on it: time, password changes and locks suffer first.
- It is gone for good: clean its remains (delete the computer object in "Users and Computers", and it cleans the rest), DNS records, sites.

## F. Signs of an attacker

| Sign | |
|---|---|
| New member in a powerful group, for some minutes | |
| A login of an administrator at 3 in the morning, from a normal computer | |
| Many requests for service tickets from one account | Somebody collects tickets to guess passwords |
| Replication requests from a machine that is **not** a controller | Somebody copies all passwords |
| Log cleared (1102) | |
| New policy linked to everything | Often minutes before the encryption |

Do not log in there with an administrator account "to look". Take the network away, save the facts, `security-incident`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

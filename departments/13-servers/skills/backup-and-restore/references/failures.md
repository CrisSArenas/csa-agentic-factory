# Backup failures: sign, cause, proof, repair

## A. Green, and worthless

| What was wrong | How one could have seen it |
|---|---|
| A new disk `/data2` was never added | Compare the list of mounted disks with the list in the backup, each night |
| The folder was empty, because the drive was not mounted | Size against yesterday |
| Files that were open were left out. That was the mailbox | Read the list of what was **skipped** |
| The dump of the database ended after 2 GB, and the script did not look at the code | `set -o pipefail`, and a size check |
| Everything is encrypted, and the key was only on the server | Restore on **another** machine |
| The program changed its format, and the old version does not exist anymore | Test also an **old** backup, and keep the program |
| Since March, nobody gets the mail | Alert for silence |

## B. The backup does not run

| Sign | Cause |
|---|---|
| Takes longer each night, until it meets the morning | It reads all files to find the changed ones. Snapshots, or a tool that knows the changed blocks |
| `repository is locked` | An old run died. First look if one is **really** running |
| `no space left` | Nobody cleans up, or the lock prevents it, as planned. Calculate |
| VSS error on Windows | `vssadmin list writers`. Which one is broken? Restart this service |
| The snapshot of a VM stays, and grows | Alert for snapshots older than a day |
| Network is full at 9:00 | Limit for the speed in the daytime |

## C. The restore does not work

1. **Calm.** Nothing is written to the old place. Two people.
2. What exactly, from when? The newest backup is not always the right one.
3. To a new place. Look. Then decide.

| Sign | Cause | What now |
|---|---|---|
| Checksum is wrong | Damaged | The one before, or another copy. Then: why? Disk, memory |
| Files there, rights gone | Another user, another system | Restore as root, or with a list of rights |
| Starts, and does not find anything | Names, addresses, license, secrets | That belongs into the page |
| Far too slow | Small files, one stream, cold storage | Several streams. The most important folders first |
| The machine starts, and is thrown out of the domain | Its password is older | See `active-directory` |
| Two of them exist now | The old one came back to life | Only one on the network |

## D. Ransomware

**Before** you bring back anything:

1. Take the network away, and do not switch off. The memory can contain keys.
2. Protect the backups: disconnect, change access, look who logged in there.
3. `security-incident`. Police and insurance, by your plan. The time for reports to authorities is running (in the EU 72 hours, if data of people is affected).
4. **Since when were they inside?** Backups after this day contain their door. Data from them: yes. Programs and systems: no.
5. A clean place: new network, new machines from code, new passwords.
6. Check data while bringing it back: scan, number of files, can they be opened?
7. In the planned order. Nothing goes back into the old network.

The normal time is days to weeks, and not hours. Say that on the first day.

## E. Something was deleted, and there is no backup

- Stop writing. On a server: unmount, or read-only. On an SSD with `TRIM`, it is mostly gone.
- Is a program still running that has it open? `/proc/PID/fd/`.
- Snapshots of the storage, of the host, of the cloud? Old copies at a colleague, in a mail, in the test system, at the customer?
- Cloud: many services can get back deleted things for some days. Call **today**.
- Copy the disk completely, and only search in the copy.

## F. The lock is a problem

- Personal data must be deleted, and it is locked. Plan before: short times, or an own key for each customer. Throw the key away, and it is deleted.
- 40 TB locked by mistake for 7 years. So first with a day.
- Keeping for longer than the law allows is also a fault.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

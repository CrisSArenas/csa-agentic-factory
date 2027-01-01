# Windows Server failures: sign, cause, proof, repair

## A. A service does not start

| Message | Cause | Repair |
|---|---|---|
| 1069, "logon failure" | Password changed, or the right "log on as a service" is missing (a group policy removes it again) | Managed account (gMSA). Put the right into the policy |
| 1053, "did not respond in time" | Slow start, missing .NET version, or it checks a certificate on the internet and cannot reach it | Start the program by hand, and read its message |
| 1067, "terminated unexpectedly" | The program itself | Application log, 1000 and 1026 |
| 1068, "dependency" | Another service is missing | Start this one first |
| 5, "access denied" | Rights on folder or registry | Process Monitor, filter for `ACCESS DENIED` |
| Runs by hand, and not as a service | Mapped drives (`S:`) exist only for a person. Other folder, other account | Complete network paths |

## B. Updates

1. What does it say? `Get-WindowsUpdateLog`, and `C:\Windows\Logs\CBS\CBS.log`, from the **first** error on.
2. Is there space? At least 10 to 20 GB on `C:`.
3. Is a restart pending from last time? Then nothing else works.
4. Damaged components: `DISM /Online /Cleanup-Image /ScanHealth` (reads). With a yes `RestoreHealth`, then `sfc /scannow`.
5. Goes back while starting ("undoing changes"): mostly a driver, a virus scanner, or too little space on the small boot partition.
6. Still nothing? Build a new one, and move. That is often quicker than the third evening.

**After the update something is broken:** look at the list of known problems for this month on the page of Microsoft. Then remove this one update, with a note and a date to install it again.

## C. Disk full

Where? With a yes, you may clean:

| Place | What |
|---|---|
| Logs of IIS (`inetpub\logs`) | Grow forever. A task that deletes old ones |
| `WinSxS` | Only with `DISM /Online /Cleanup-Image /StartComponentCleanup` |
| Shadow copies | `vssadmin list shadowstorage`. Set a limit |
| Dumps, `C:\Windows\MEMORY.DMP`, `LiveKernelReports` | Save them first, if the cause is open |
| Profiles of people who were here once | By policy |
| `pagefile.sys` | Leave it |

`C:\Windows\Installer` looks like rubbish, and is not.

## D. Slow or hanging

- Processor: which process? `svchost` contains several services: `tasklist /svc`.
- `MsMpEng` (Defender) at each large copy: exclusions only for databases and virtual disks, by the list of the maker, and not for "everything".
- Memory: "used" in the Task Manager is not enough. The list of the modified memory and the **non-paged pool** show a driver that leaks.
- Nobody is busy, and logins take minutes: it waits for a domain controller, DNS or a network drive that is gone.
- Hangs completely, each few days: a memory picture when it happens, and then look for the driver.

## E. Blue screen

1. Code and time: event 41 and 1001 (BugCheck).
2. Is there a file in `C:\Windows\Minidump`? Open it with WinDbg, `!analyze -v`. The line `IMAGE_NAME` often names the driver.
3. Always another code: memory or hardware. Always the same: driver.
4. What came last: driver, firmware, security software?
5. In a virtual machine: look at the host.

## F. File shares

| Sign | Cause |
|---|---|
| "Access denied", and the rights look right | Two locks: share **and** folder. The stricter one counts. Or a denial for a group |
| The right was given, and does not work | The person must log in again. Groups are read at login |
| Somebody sees folders that he cannot open | Switch on access-based listing |
| Slow with many small files | Virus scanner, distance, or signing on an old processor. Measure with one large file, and then with a thousand small ones |
| Old devices cannot connect anymore | SMB1 is off, or signing is demanded. That is right. Update the device, or isolate it. Do not open it for all |
| Files named `.locked`, or changed in masses | Ransomware. Switch off the **share**, take the computer that writes off the network, `security-incident` |

Rights: people into groups, groups into groups for resources, and only these on the folder. "Modify", and almost never "full control". Inheritance is broken only at the top level.

## G. IIS

| Code | Look at |
|---|---|
| 503 | The application pool stopped. After 5 crashes in 5 minutes, it is switched off. Application log |
| 500.19 | The configuration file is wrong, or a module is missing. The page names the line |
| 401.1, 401.2 | Login. For Kerberos: name of the service (SPN) |
| 404 for files that exist | File type is not registered |
| Slow after a pause | The pool went to sleep after 20 minutes |

## H. Time

More than 5 minutes of difference to the domain, and logins fail. `w32tm /query /status`. Virtual machines must not get their time from the host **and** from the domain.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

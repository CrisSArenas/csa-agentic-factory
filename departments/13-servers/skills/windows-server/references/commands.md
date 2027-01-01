# PowerShell for the first ten minutes

All commands here only read. Run them on the server, or from your computer with `Invoke-Command -ComputerName SRV -ScriptBlock { ... }`.

## State in one minute

```powershell
Get-CimInstance Win32_OperatingSystem |
  Select-Object Caption, LastBootUpTime, @{n='FreeMemGB';e={[math]::Round($_.FreePhysicalMemory/1MB,1)}}
Get-Volume | Where-Object DriveLetter |
  Select-Object DriveLetter, @{n='FreeGB';e={[math]::Round($_.SizeRemaining/1GB)}}, @{n='Free%';e={[math]::Round(100*$_.SizeRemaining/$_.Size)}}
Get-Service | Where-Object { $_.StartType -eq 'Automatic' -and $_.Status -ne 'Running' }
Get-Process | Sort-Object CPU -Descending | Select-Object -First 8 Name, Id, CPU, @{n='MB';e={[math]::Round($_.WorkingSet64/1MB)}}
```

Some automatic services stop when they have nothing to do ("trigger start", "delayed"). A stopped one is a question, and not yet a fault.

## Which resource is short?

```powershell
Get-Counter '\Processor(_Total)\% Processor Time','\System\Processor Queue Length',
  '\Memory\Available MBytes','\Memory\Pages/sec',
  '\PhysicalDisk(_Total)\Avg. Disk sec/Read','\PhysicalDisk(_Total)\Avg. Disk sec/Write' -SampleInterval 2 -MaxSamples 5
```

On a system in another language, the names of the counters are in that language.

| Value | Bad, as a rule of thumb |
|---|---|
| Processor queue | For minutes more than twice the number of cores |
| Available memory | Below 5% |
| Disk, seconds for reading or writing | Above 0.020, for a longer time |
| Pages/sec | High **together** with little memory |

## Events

```powershell
Get-WinEvent -FilterHashtable @{ LogName='System'; Level=1,2; StartTime='2026-05-04 08:50'; EndTime='2026-05-04 09:10' } |
  Select-Object TimeCreated, Id, ProviderName, @{n='Text';e={($_.Message -split "`n")[0]}}
```

`-FilterHashtable` is quick. Reading everything and filtering afterwards takes minutes.

| Log | Id | Means |
|---|---|---|
| System | 41 | Went off without a proper end: power, blue screen, hard reset |
| System | 1074 | Somebody or something asked for a restart. The text says who |
| System | 6008 | The last end was unexpected |
| System | 7031, 7034 | A service died |
| System | 7000, 7009 | A service did not start, or not in time |
| System | 153, 129 | The disk answers late, or was reset |
| System | 2004 (Resource-Exhaustion) | Memory is short. It names the three largest |
| Application | 1000, 1026 | A program crashed. 1026 is .NET, with the reason |
| Security | 4624, 4625 | Login, failed login |
| Security | 4720, 4732 | New user, added to a local group |
| Security | 1102 | **The security log was cleared.** Always ask why |

## Why does this program hang?

```powershell
Get-NetTCPConnection -OwningProcess PID | Group-Object RemoteAddress, State | Sort-Object Count -Descending
(Get-Process -Id PID).Threads | Group-Object ThreadState, WaitReason | Select-Object Count, Name
```

Many connections to one address in `SynSent`: it waits for a system that does not answer. For more, use Process Explorer and Process Monitor from Microsoft Sysinternals.

## Restart pending?

```powershell
Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'
```

## Tasks and their accounts

```powershell
Get-ScheduledTask | Where-Object State -ne 'Disabled' | Get-ScheduledTaskInfo |
  Where-Object LastTaskResult -ne 0 | Select-Object TaskName, LastRunTime, LastTaskResult
Get-CimInstance Win32_Service | Where-Object { $_.StartName -notmatch 'LocalSystem|NT AUTHORITY|NT SERVICE' } | Select-Object Name, StartName
```

The second one finds services that run with the account of a person.

## Who has a file open?

```powershell
Get-SmbOpenFile | Where-Object Path -like '*budget*' | Select-Object ClientUserName, ClientComputerName, Path
```

## Checked

Checked on 2027-01-01: [what is new in Windows Server 2025](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-windows-server-2025), [hotpatch](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch), [Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview), [life cycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

---
name: linux-troubleshooting
description: "Finds why a Linux server is slow, full, hanging or does not start, by asking processor, memory, disk and network in a fixed order. Use for high load, 100% CPU, out of memory, OOM killer, No space left on device, Too many open files, a service that fails to start, a read-only filesystem, a server that does not boot, or when someone says the server is slow."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Linux troubleshooting

"The server is slow" has only a few possible meanings: somebody waits for the processor, for memory, for the disk, for the network, or for another program. Linux counts each of these waits. So measure the waits first, and look at programs after that.

## When to use

- Slow, hanging, full, or dead services
- Messages in the log that nobody understands
- It does not start, or it is read-only
- Not for the network alone. Use `network-troubleshooting`. Not inside Kubernetes. Use `kubernetes-troubleshooting`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading states, logs, `/proc`, the script | Restarting a service or the machine |
| | `kill`, deleting files, changing settings, `fsck` on a mounted disk (**never**) |

**Before a restart, save the evidence.** After it, the memory, the processes and often the cause are gone. Two minutes: the script, `ps`, `dmesg`, the journal of the last hour.

If users are down: a restart can be right. But write down that the cause is still open.

## Steps

### 1. Sixty seconds

```
python3 scripts/linux_look.py
```

It reads `/proc` and the disks, changes nothing, and names the resource that is short. Without Python:

```
uptime; cat /proc/pressure/{cpu,memory,io}; free -m; df -h; df -i; dmesg -T | tail -20
```

### 2. Which one is waiting?

The pressure values (PSI) tell for how many percent of the time work had to wait:

| High | Means | Go to |
|---|---|---|
| `cpu some` | Programs wait for the processor | [failures](references/failures.md), A |
| `memory some` or `full` | It moves pages instead of working | B |
| `io some` or `full` | It waits for the disk | C |
| None of them, and still slow | The program waits for something else: lock, database, network | D |

High **load** alone says little. On Linux, it counts also those that wait for the disk. Load 40 with a quiet processor is a disk or network storage problem.

### 3. Who is it?

```
ps -eo pid,ppid,stat,wchan:20,pcpu,pmem,etime,args --sort=-pcpu | head -15
systemd-cgtop -n 1            by service
iotop -bon 1 | head           who uses the disk (root)
```

State `D` means: hangs in the kernel, mostly disk or network storage. It cannot be killed. `Z` is dead, and its parent does not look.

### 4. Since when, and what changed?

- Packages: `/var/log/dpkg.log`, `/var/log/apt/history.log`, or `dnf history`
- Starts: `last -x reboot`, `journalctl --list-boots`
- Files in `/etc` of the last two days: `find /etc -mtime -2 -type f`
- Timers: `systemctl list-timers`. What ran at that minute?
- History of the numbers: monitoring, or `sar`

### 5. Write two causes, and test the cheaper one

With the sentence "if this is true, I would see ...".

### 6. Smallest repair, with a yes

End the one process, free the one disk, restart the one service. Not the machine.

### 7. Prove it

The same numbers as in step 1, and a real request of a user. Then again after an hour, or after twice the time it needed to become bad.

### 8. So that it does not come back

A limit for this service, an alert **before** the point of pain (disk at 80%, pressure above 20% for 10 minutes), a cleanup, or a repair in the program.

## Done when

- The sentence "X waited for Y, because Z" is proven by a number
- The same number is good now, and still good later
- There is an alert that would have come before the users
- What was only a bandage has a task

## Common mistakes

- Restarting first. It "helps", and returns on Saturday.
- "Only 200 MB free!" Look at `available`, and not at `free`. Linux uses free memory as a cache, and gives it back.
- Deleting a log file that is still open. The space does not come back.
- `chmod -R 777`, and then wondering why SSH refuses the keys.
- Believing the average of the day. Look at the minute.
- Changing kernel settings from a blog of 2014.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | You know the resource or the message |
| [references/commands.md](references/commands.md) | The right command, and how to read it |
| [references/example.md](references/example.md) | A disk that is full and empty at once |
| `scripts/linux_look.py` | First look. Read-only, no root needed |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

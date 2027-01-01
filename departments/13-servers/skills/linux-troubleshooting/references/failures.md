# Linux failures: sign, cause, proof, repair

## A. Processor

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| One process at 100%, one core | A loop, or a program that can use only one core | `top -H -p PID`, then `perf top -p PID` if available | Repair the program. More cores do not help |
| Much `sy` (system) | Very many small system calls, or a fight for locks in the kernel | `strace -c -f -p PID` for 10 seconds. It slows the program down, so ask first | Larger packages, fewer calls |
| Much `st` (steal) | The host gives the processor to others | `vmstat 1` | Talk to the provider, another size |
| Everything is a little slow, and the processor is at 60% | A limit of the container or service | `cpu.stat`: does `nr_throttled` rise? | Raise or remove the limit |
| Unknown program with a strange name, full load | Somebody mines coins | Where is the file, who started it, which addresses? | Do **not** only kill it. `security-incident` |

## B. Memory

- **`Out of memory: Killed process 1234 (java)`** in `dmesg`. The kernel ended somebody to save the rest. The one that dies is the largest, and not always the guilty one.
- **Prove:** was it the whole machine, or the limit of a service? The message says `constraint=CONSTRAINT_MEMCG` for a limit.
- **Leak or too small?** Memory over days. Only up: leak. Up with the number of users: too small.
- **Swap:** some used swap is normal. A constant coming and going (`si`, `so` in `vmstat 1`) is bad.
- **Repair:** limit for the service (`MemoryMax=`), so that only it dies. Then repair the leak, or plan more.
- **Where is it?** `smem`, or `PSS` in `/proc/PID/smaps_rollup`. Shared memory and `tmpfs` (`df -h /dev/shm /tmp /run`) count too, and are in no process.

## C. Disk

### `No space left on device`

Three different reasons with the same message:

| Check | If full |
|---|---|
| `df -h` | Space. `du -xh / --max-depth=2 | sort -h | tail -20`. `-x` stays on this disk |
| `df -i` | Number of files. Millions of tiny ones, mostly sessions or mail. `find / -xdev -type f | cut -d/ -f2-4 | sort | uniq -c | sort -n | tail` |
| Both have room | A quota, or a limit for `inotify`. The second one gives the same message |

**`du` finds less than `df`?** A deleted file is still open: `lsof +L1`. Restart this service, or empty the file through `/proc/PID/fd/N`. Or something lies hidden **under** a mounted folder.

**Free space quickly and safely:** `journalctl --vacuum-size=500M`, the cache of the package manager, old kernels through the package manager, old container images. Not: files that you do not know.

### Slow disk

- `iostat -xz 1`: `await` is the waiting time. `%util` says little for SSD and network disks.
- In the cloud: a limit for operations or for throughput. Exactly flat curve at a round number? That is it.
- Many in state `D` and NFS: the **server** of the storage.

### Read-only

`Remounting filesystem read-only` in `dmesg`: the kernel found errors, and protects the data. Do not simply mount it again. Save the data, look at the disk (`smartctl -a`), then check it **unmounted**.

## D. Nothing is short, and it is slow

- It waits for somebody else: `ss -tnp` shows connections to the database or an API. How long do these need?
- DNS: each start of a connection takes 5 seconds. See `dns`.
- A lock: many processes in the same `wchan`.
- Randomness, time: after the start of very small machines. Is the clock right? `timedatectl`.
- Too few workers: all are busy **waiting**.

## E. A service does not start

```
systemctl status NAME
journalctl -u NAME -b --no-pager | tail -50
```

| Message | Cause |
|---|---|
| `status=203/EXEC` | The file does not exist, is not executable, or its first line is wrong (Windows line ends!) |
| `status=200/CHDIR` | The working folder is missing |
| `status=217/USER` | The user is missing |
| `status=226/NAMESPACE` | A path in the protection settings does not exist |
| `Address already in use` | `ss -ltnp` shows who |
| `Permission denied`, and the rights look right | SELinux or AppArmor: `ausearch -m avc -ts recent`, or `journalctl -k | grep -i apparmor` |
| `start request repeated too quickly` | It dies again and again. Look at the **first** error. Then `systemctl reset-failed` |
| Works by hand, and not as a service | Other user, other folder, no `PATH`, no login profile |

## F. Limits

| Message | Look at |
|---|---|
| `Too many open files` | `cat /proc/PID/limits`. For services `LimitNOFILE=`, and not `limits.conf`. But first ask: why so many? Perhaps it never closes them |
| `Resource temporarily unavailable`, `fork: retry` | Number of processes: `TasksMax=`, or a user with too many |
| `Cannot assign requested address` | Outgoing ports are used up. Reuse connections |

## G. It does not start, or you cannot get in

1. Console of the provider, or screen. What is the **last** line?
2. Waiting for a disk that is gone: a line in `/etc/fstab` without `nofail`.
3. New kernel: choose the old one in the boot menu.
4. Emergency mode: the disk is often read-only: `mount -o remount,rw /`.
5. Disk to another machine, repair it there, bring it back. In the cloud, this is the normal way.
6. SSH refuses: disk full, wrong rights of the home folder, a broken `sshd_config` (`sshd -t`), or the firewall.

## H. The clock

Wrong by minutes: logins (Kerberos, one-time codes) and certificates fail, and logs do not fit together. `chronyc tracking`. Virtual machines after a pause are typical.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

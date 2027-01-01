# Commands, and how to read them

All of them only read. Those marked with **root** show more as root.

## The first two minutes

| Question | Command | Look at |
|---|---|---|
| How long running, how many wait? | `uptime` | Three numbers: 1, 5, 15 minutes. Rising or falling? Compare with `nproc` |
| What waits? | `cat /proc/pressure/cpu` (`memory`, `io`) | `some avg60=`: percent of the last minute in which at least one had to wait. `full`: all had to |
| Memory | `free -m` | `available` |
| Space | `df -h -x tmpfs -x overlay`, `df -i` | Above 90% |
| The kernel speaks | `dmesg -T --level=err,warn | tail -30` **root** | `killed`, `I/O error`, `blocked for more than 120 seconds`, `link is down` |
| Which services are ill? | `systemctl --failed` | |

## Processor

```
vmstat 1 5
```

| Column | Meaning |
|---|---|
| `r` | Want to run. Much larger than the number of cores: too little processor |
| `b` | Hang, mostly on the disk |
| `si`, `so` | Swapping. Should be 0 |
| `us`, `sy` | Programs, kernel |
| `wa` | The processor is idle, and somebody waits for the disk |
| `st` | Taken away by the host |

The **first** line is the average since the start. Ignore it.

`pidstat 1 5` shows it for each process. `mpstat -P ALL 1 3` for each core: one at 100% and the rest quiet is another problem than all at 60%.

## Memory

| Question | Command |
|---|---|
| Who uses it, honestly shared? | `smem -tk -s pss | tail` |
| One process | `grep -E 'Pss|Swap' /proc/PID/smaps_rollup` |
| Limit and use of a service | `systemctl show NAME -p MemoryCurrent -p MemoryMax` |
| Was somebody killed? | `journalctl -k --grep='killed process' --since '-7d'` |
| The cache of the kernel | `slabtop -o | head -15` **root** |

## Disk

| Question | Command |
|---|---|
| How busy, how slow? | `iostat -xz 1 5`: `r_await`, `w_await` in ms |
| Who writes? | `pidstat -d 1 5`, `iotop -bon 3` **root** |
| What is large? | `du -xh / --max-depth=2 2>/dev/null | sort -h | tail` |
| Deleted and still open | `lsof +L1` **root** |
| Health | `smartctl -H -A /dev/sda` **root**, or the page of the provider |
| Mounted how? | `findmnt`, and `grep ' ro,' /proc/mounts` |

## Processes

```
ps -eo state,pid,ppid,wchan:25,etime,args | awk '$1 ~ /D|Z/'
```

| State | Meaning | Can it be ended? |
|---|---|---|
| R | Runs or wants to | Yes |
| S | Sleeps, normal | Yes |
| D | Hangs in the kernel | No. Repair what it waits for |
| T | Stopped | Yes |
| Z | Dead. Only its entry is there | Its parent must look, or end |

`cat /proc/PID/cmdline | tr '\0' ' '`, `ls -l /proc/PID/cwd /proc/PID/exe`, `cat /proc/PID/cgroup`: who is this really, and to which service does it belong? The environment (`/proc/PID/environ`) contains secrets. Do not copy it into reports.

## Logs

| Question | Command |
|---|---|
| One service, since yesterday | `journalctl -u NAME --since yesterday --no-pager` |
| The last start before this one | `journalctl -b -1 -p err` |
| Around one minute | `journalctl --since '2026-05-04 03:10' --until '2026-05-04 03:20'` |
| How much space does it take? | `journalctl --disk-usage` |
| Is it kept after a restart? | The folder `/var/log/journal` must exist |

## Look into a running program

These can slow it down or stop it for a moment. Ask first in production.

| Question | Command |
|---|---|
| What does it ask the kernel? | `strace -f -tt -T -p PID`, a few seconds |
| Where does the time go? | `perf record -F 99 -g -p PID -- sleep 20`, then `perf report` |
| Which files and connections? | `lsof -p PID`, `ss -tnp | grep pid=PID` |

## Network, short

`ss -s` (how many connections), `ss -ltnp` (who listens), `ip -s link` (errors). For more, `network-troubleshooting`.

## Checked

Checked on 2027-01-01: [pressure values](https://docs.kernel.org/accounting/psi.html), [memory settings of the kernel](https://docs.kernel.org/admin-guide/sysctl/vm.html), [services in systemd](https://man7.org/linux/man-pages/man5/systemd.service.5.html), [their protection](https://man7.org/linux/man-pages/man5/systemd.exec.5.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

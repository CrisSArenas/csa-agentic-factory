# Decisions for Linux servers

## Which distribution?

| Situation | Choice |
|---|---|
| No requirement, cloud or web | Ubuntu LTS or Debian stable |
| A program that is only supported on Red Hat (databases, SAP, hospitals) | Red Hat Enterprise Linux, or Rocky or Alma if the maker accepts it |
| Only in AWS | Amazon Linux is fine. But you are bound to it |
| Only containers run on it | A minimal system for containers (Flatcar, Bottlerocket, Talos) |
| The newest of everything | Not on a server |

**One** for all is worth more than the best for each. Look up the end of support on the page of the maker, and not in a blog. Plan the move a year before.

Jumping over versions in place works mostly, and sometimes not. Better: new server beside it, move, switch off. With code, this is a morning.

## How large?

Measure the old one for two weeks: processor and memory at the **busiest** hour, disk operations, growth. Without an old one: start small, in a cloud that can grow it with a restart.

| | Aim at the busiest hour |
|---|---|
| Processor | 50 to 60% |
| Memory | 70%, and the cache needs room too |
| Disk | 60% when new |

These are common starting points. Swap: a small one (1 to 4 GB) as a cushion, and an alert when it is really used. Not for databases that lock their memory.

## Which file system?

| | When |
|---|---|
| ext4 | Always fine |
| XFS | Large files, many parallel writers. It can grow, and **not** shrink |
| ZFS, Btrfs | Snapshots and checksums are needed, and somebody knows them |

RAID protects against a broken disk. It is not a backup. In the cloud, the provider already does it.

## Updates: how brave?

| Kind | How | Restart |
|---|---|---|
| Security | By itself, each day, at different hours on redundant servers | Window each month |
| All others | Each month, test first, then production after 3 to 7 days | The same |
| Kernel | Live patching, if the price fits. But also then a restart each quarter | |
| A hole that is being used right now | Within 24 hours, also without the window | At once |
| Programs of your own | Not by the system. With your releases | |

Does it need a restart? On Debian and Ubuntu, the file `/var/run/reboot-required` exists. On Red Hat, `needs-restarting -r`. Services that still use old libraries: `needrestart`, or `needs-restarting -s`.

Redundant servers: never both in the same night.

## Timer or cron?

| | systemd timer | cron |
|---|---|---|
| Output | In the journal, with a state | Mail that nobody reads |
| Missed, because the machine was off | `Persistent=true` catches up | Lost |
| Two at once | Does not happen | Happens. Needs `flock` |
| Limits | Like a service | None |
| Quick to write | No | Yes |

New ones as a timer. And in both cases, an alert when it has **not** run. A job that dies silently is the normal case.

## Where do secrets live?

From good to bad: an identity of the machine in the cloud, without any secret. A secret store that gives it at the start. `systemd` credentials (`LoadCredentialEncrypted=`). A file that only the service can read (0600). An environment variable in the unit file: no.

## How many things on one server?

One purpose for each. If the second thing needs other restarts, other rights or another owner, it is another server or a container. Exception: very small offices.

## By hand, image or code?

| | Good | Bad |
|---|---|---|
| By hand | Nothing | Cannot be repeated |
| Code on a running server | Easy to begin | Drifts over the years |
| **New image, replace the server** | Each one is equal. Back in a minute | Needs data outside, and some practice |

For web and application servers, the third is the goal. For databases and old programs, the second.

## Checked

Checked on 2027-01-01: [Ubuntu releases](https://ubuntu.com/about/release-cycle), [Red Hat life cycle](https://access.redhat.com/support/policy/updates/errata), [services in systemd](https://man7.org/linux/man-pages/man5/systemd.service.5.html), [their protection](https://man7.org/linux/man-pages/man5/systemd.exec.5.html), [journal settings](https://man7.org/linux/man-pages/man5/journald.conf.5.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

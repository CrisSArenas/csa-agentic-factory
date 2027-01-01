---
name: linux-server
description: "Sets up and runs Linux servers that can be rebuilt at any time: choice of system, disks, users, services with systemd, updates, logs, monitoring and handover. Use when installing a new Ubuntu, Debian, Red Hat, Rocky or Amazon Linux server, writing a systemd unit, planning patches, moving an old server, or when a server was set up by hand and nobody can repeat it."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Linux server

The question is not "does it run?", but "can we build it again tomorrow, without the person who did it?" A server that only one person can rebuild is a risk with a power cord. So everything that matters goes into files: what is installed, what runs, where the data is, and who is called.

## When to use

- A new server, or an old one that must be moved
- A program should run as a service
- Updates, restarts, end of support
- Taking over servers from somebody who has left
- For safety settings use `linux-hardening`. For a fault use `linux-troubleshooting`

## First: do you need a server?

| You want | Perhaps better |
|---|---|
| A website without own logic | Object storage and a CDN |
| One small program with HTTP | A container service of the cloud |
| A database | A managed one. See `database-lead` |
| A job each night | The scheduler of the platform that you already have |

Each server needs updates, backups, monitoring and somebody at night. Is there a good reason? Then go on.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Everything on a new server that nobody uses | Updates and restarts in production |
| Reading an old one | Changing disks, network, users on a used one |

## Steps

### 1. Write one page

Purpose, owner, who is called, RPO and RTO, data on it (personal?), who reaches it from where, end of life. This page stays with the code of the server.

### 2. Choose the system

One distribution for the company, in a version with long support. See [decisions](references/decisions.md). Write down the end of support, with a date in the calendar one year before.

### 3. Build it from code

An image or a small installation, and then Ansible or cloud-init (`ansible-automation`). Also for a single server. Test: delete it, build it again, compare.

### 4. Separate what fills up

System, data and logs on different disks or volumes. If logs fill their disk, the system lives on. Use LVM, so that you can grow later. In `/etc/fstab` use the UUID, and `nofail` for disks that are not needed for the start.

### 5. Users and access

People have their own accounts, log in with keys, and use `sudo`. Each program has its own user without a shell. Nobody works as `root`.

### 6. Each program is a service

```ini
[Unit]
Description=Shop API
After=network-online.target
Wants=network-online.target

[Service]
User=shop
ExecStart=/opt/shop/bin/server
EnvironmentFile=/etc/shop/env
Restart=on-failure
RestartSec=5
TimeoutStopSec=30
MemoryMax=2G
NoNewPrivileges=yes
ProtectSystem=strict
ReadWritePaths=/var/lib/shop
PrivateTmp=yes

[Install]
WantedBy=multi-user.target
```

`systemd-analyze verify FILE` finds typing errors, and `systemd-analyze security NAME` shows how open it is. No `screen`, no `nohup`, no line in `rc.local`.

### 7. Updates

Security updates by themselves, each day. Restarts in a window each month, one server after the other. Test first, production some days later. See [decisions](references/decisions.md).

### 8. See what happens

- Numbers: disk (with "full in X days"), pressure, memory, service down, time, restart needed, certificate, age of the last backup
- Logs go to another machine, with a limit here
- An alert reaches a **person**, and says the first step

### 9. Backup, and a restore

See `backup-and-restore`. The server itself does not need a backup if it can be built from code. The **data** does.

### 10. Prove it

Restart it: does **everything** come back alone? Cut the power of the test machine. Then let somebody else build it, with the page and the code only. Measure the time.

## Done when

- After a restart, all services run, without a hand
- A second person has built it again, and the time is known
- Updates, backup and alerts were each seen working once
- The page has an owner and an end date

## Common mistakes

- "Only quickly by hand". Two years later, nobody knows what was done.
- No restart for 900 days, and being proud of it. Nobody knows if it comes back.
- The program runs as root, because the port is below 1024. Use `AmbientCapabilities=CAP_NET_BIND_SERVICE`, or a proxy.
- Secrets in the unit file. Everybody on the machine can read it.
- Everything on one disk.
- A cron job whose errors go nowhere.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | System, size, disks, updates, timer or cron |
| [references/failures.md](references/failures.md) | After updates, restarts, moves. Taking over an old one |
| [references/example.md](references/example.md) | Moving a server that nobody knew anymore |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

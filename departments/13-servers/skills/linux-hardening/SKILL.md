---
name: linux-hardening
description: "Makes Linux servers hard to break into and limits the damage if it happens: SSH, users, sudo, services, firewall, updates, logging and checks against a baseline such as CIS. Use when securing a new or existing Linux server, after a failed audit, for SSH brute force, root logins, open ports, SELinux, AppArmor, systemd sandboxing, or before a server goes to the internet."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Linux hardening

Attackers do not need clever tricks. They need an old program, a reused password, or a service that somebody forgot. So begin there, and leave the 200 kernel settings of the checklists for the end. And plan for the case that somebody gets in: what can he reach then, and would you see it?

## When to use

- A new server, before it is used
- An existing one, after a review or an audit
- It must be reachable from the internet
- A baseline such as CIS is demanded
- Signs that somebody is **already** inside: stop here, and use `security-incident`

## Safety first

| Free to do | Needs a yes, and a second open session |
|---|---|
| Reading settings, listing ports and users | Everything about SSH, firewall, `sudo`, PAM |
| Checking against a baseline, without repairing | Letting a tool repair everything by itself. It **will** break something |

For SSH: keep one session open, check the file with `sshd -t`, reload, and log in with a **second** session. Close the first one only then.

## Steps

### 1. What is open?

```
ss -ltnup                        what listens, on which address, which program
systemctl list-unit-files --state=enabled
awk -F: '$3==0 || $7 !~ /nologin|false/' /etc/passwd
```

Look from **outside** too. For each open port: who needs it? Everything else goes off. Removed is better than closed.

### 2. Updates

Security updates by themselves, and a restart plan. This is worth more than all the following points together. Programs that did not come from the package manager (`/opt`, containers, libraries) need their own way.

### 3. Access

| Setting | Value |
|---|---|
| Login | Keys or certificates. `PasswordAuthentication no` and `KbdInteractiveAuthentication no` |
| `root` | `PermitRootLogin no` |
| Who | `AllowGroups ssh-users` |
| Keys | With a passphrase, or on a hardware key. One for each person and device |
| Where from | Not the complete internet. Through a VPN, an access by identity, or the session service of the cloud |
| `sudo` | By group, with a password, and no `NOPASSWD: ALL` |

Write it into a file of its own in `/etc/ssh/sshd_config.d/`. Then check what really counts with `sshd -T`. The **first** value that is found wins, and cloud images often bring a file with an earlier name.

### 4. Firewall

Incoming: closed, except the list. Outgoing: a database server needs no internet. See `firewall-rules`.

### 5. Put each service into a box

Own user, and the protection of systemd:

```ini
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
PrivateDevices=yes
CapabilityBoundingSet=
RestrictAddressFamilies=AF_INET AF_INET6 AF_UNIX
SystemCallFilter=@system-service
```

Add one after the other, and test. `systemd-analyze security NAME` shows the progress. SELinux or AppArmor stay **on**.

### 6. Secrets

Find them: `.env`, old scripts, history files, backups of configurations in the web folder. Rights 0600, or better a secret store.

### 7. Logs that an attacker cannot delete

Logins, `sudo`, new users, changes of important files: send them at once to another machine. An alert for a few things that are really rare: new user, new SSH key, login from a new country, a service that starts new.

### 8. Compare with a baseline

Take CIS level 1 or the one of your distribution, with OpenSCAP or Lynis. Do not aim for 100%. For each open point: repaired, or a reason with a name. Put the repairs into code, so that each new server has them.

### 9. Prove it

- From outside: only the wanted ports answer
- Login with a password: refused. As `root`: refused
- From inside the service (as its user): reading `/home`, writing to `/etc`, a connection to a strange address: all refused
- A new user was created on purpose: the alert came

## Done when

- The four tests pass, and run again each month by themselves
- All settings are in code, and a new server is born with them
- Open points have a reason and a date
- Somebody knows what to do when the alert comes

## Common mistakes

- Another port for SSH, and feeling safe. It only makes the log quieter.
- Switching off SELinux because one program did not run.
- 300 settings from a list, and the web program is four years old.
- The same key for all people, in the chat.
- Hardening by hand, and the next server is open again.
- Closing incoming, and leaving outgoing completely open.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | What brings how much, SSH ways, baselines, containers |
| [references/failures.md](references/failures.md) | Locked out, service is broken, signs of a break-in |
| [references/example.md](references/example.md) | One server, before and after, with an attack as a test |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

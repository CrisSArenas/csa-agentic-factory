# Hardening failures: sign, cause, proof, repair

## A. Locked out

| Sign | Cause | Repair (through the console) |
|---|---|---|
| `Permission denied (publickey)` | Rights: home folder, `.ssh` (700), `authorized_keys` (600), or the wrong user | `journalctl -u ssh`. It names the reason: "bad ownership or modes" |
| The same, and the rights are right | `AllowGroups` without you. Or SELinux after copying the home folder: `restorecon -R` on the folder with the keys | Add your group, run `restorecon`, try with a second window |
| `Connection refused` | The service does not run, because of a typing error | `sshd -t` |
| Timeout | Firewall | Allow the port, for your network only |
| `Too many authentication failures` | Your computer offers ten keys, one after the other | `ssh -o IdentitiesOnly=yes -i KEY` |
| `sudo: not in the sudoers file` | The group was changed in this session | Root through the console, or boot into rescue |

**Before** each change: console tried, second session open. In the cloud: how do I get in without the network?

## B. A service is broken after hardening

1. What did it want to do, and who forbade it?

| Who | Log |
|---|---|
| systemd | `journalctl -u NAME`: `Read-only file system`, `status=226/NAMESPACE`, `SIGSYS` (system call filter) |
| SELinux | `ausearch -m avc -ts recent`, then `audit2why` |
| AppArmor | `journalctl -k | grep DENIED` |
| Firewall | Its log |

2. Is the wish of the program **right**? A web program that wants to write into its own code is a sign, and not an obstacle.
3. Allow exactly this: one path, one port. SELinux: `semanage port`, `semanage fcontext`, a switch with `setsebool`. Not: permissive for everything.

`audit2allow` writes a rule that allows **everything** that was seen. Read it first. It can contain the attack.

## C. The setting does not work

- SSH: another file comes first. `sshd -T | grep -i passwordauth` shows the truth. In cloud images, often `50-cloud-init.conf`.
- sysctl: a later file wins. `sysctl --system` shows the order.
- The setting was made, and the service was not loaded again.
- PAM: the order of the lines counts. One `sufficient` line above, and the rest is not asked.
- Updates "by themselves": the timer runs, but only for one package source. Look into its log, and not into its configuration.

## D. The audit is red

| Sign | What now |
|---|---|
| 140 open points | Sort by effect (see [decisions](decisions.md)). Repair 20, and give reasons for the rest |
| The tool reports an old version, and the hole is closed | Distributions bring repairs back into old version numbers. Look up the note of the distribution for this CVE |
| The same point returns each month | It was repaired by hand. Into code |
| The rule makes no sense here | Exception with reason, name, date. That is allowed |

## E. Is someone inside?

Look, **without changing anything**:

| Look at | Strange is |
|---|---|
| `last`, `journalctl -u ssh` | Logins at strange hours, from strange places |
| `/etc/passwd`, `authorized_keys` of **all** users, also of service users | New lines |
| Timers, crontabs, enabled services | New ones, with harmless names |
| `ss -tnp` | Long connections to unknown addresses |
| `ls -l /proc/*/exe | grep deleted` | Programs whose file is gone |
| Files in `/tmp`, `/dev/shm`, `/var/tmp` that are executable | A program without a package, started from there |
| `rpm -Va`, `debsums -c` | Changed system programs |
| Gaps in the log | Hours without a line on a busy server |

The tools on this machine can lie. Look at the central logs and at the network too.

Found something? Do not delete it. Take the network away (in the cloud: an empty security group, and a snapshot of the disk). Then `security-incident`. And all secrets that lay on this machine are known to others now.

## F. Too much of it

- Passwords that change each 30 days: people write them on paper. Long ones, without a fixed change, and a second factor.
- Accounts locked after 3 tries: anyone can lock out everyone. Slow down instead of locking.
- 60 alerts a day: nobody looks at number 61, which is the real one.

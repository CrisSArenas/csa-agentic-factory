# Server failures: sign, cause, proof, repair

## A. After a restart, something is missing

| Sign | Cause | Repair |
|---|---|---|
| A service does not run | It was started by hand, and never enabled | `systemctl enable NAME`. Look at all: what runs now, and is not enabled? |
| It starts, and dies, and later it works | It starts before the network, the disk or the database is ready | `After=` **and** `Wants=network-online.target`, `RequiresMountsFor=/data`. And the program should try again by itself |
| The machine waits for 90 seconds, or forever | A disk in `fstab` that is gone | `nofail,x-systemd.device-timeout=10` |
| Firewall rules, routes, addresses are gone | Set by hand | Into the configuration, or into code |
| Another kernel, and a driver is missing | The update of weeks ago is active only now | Start with the old one. Then repair the driver |
| Everything is there, and the address is another one | DHCP | A fixed reservation |

**So:** restart after each change to the start, and not first when the power fails.

## B. After an update

| Sign | Cause | What now |
|---|---|---|
| The service reads an old setting no more | The package brought a new configuration. Yours lies beside it: `.dpkg-dist`, `.rpmnew`, `.rpmsave` | Compare, and join |
| "held back", broken dependencies | A foreign package source | Which one, and is it still needed? |
| Old hole, although the package is new | The program still uses the old library in memory | `needrestart`. Restart the service |
| Everything is broken | | Back to the snapshot of before, or `dnf history undo N`, or the old version with `apt install NAME=VERSION` |
| `/boot` is full | Old kernels | Remove through the package manager, and keep the running one and one older |

Before a larger update: snapshot, list of packages (`dpkg -l`, `rpm -qa`), and a test that says "it works".

## C. Jobs

| Sign | Cause |
|---|---|
| Works by hand, and not in cron | No `PATH`, no environment, another folder. Write complete paths |
| Runs twice | Two servers with the same code, or the last one was still running |
| Did not run in March | The hour does not exist when the clock changes. Use UTC, or not between 2 and 3 |
| Has failed for months | Nobody gets the message. An alert when the **success** is missing |

## D. Logs

- The journal forgets everything after a restart: `/var/log/journal` is missing, or `Storage=volatile`.
- It eats the disk: `SystemMaxUse=` in `journald.conf`.
- Rotation does not work: the program keeps the old file open. Signal after turning, or `copytruncate`.
- Lines are missing: a limit for the rate (`RateLimitBurst=`). The line "Suppressed N messages" tells it.

## E. Taking over an old server

Nobody knows what it does. Do not switch it off "to see who shouts". First look, for two to four weeks:

| Question | Where |
|---|---|
| Who talks to it? | `ss -tn` each minute into a file, or flow logs of the network |
| What runs? | `systemctl list-units --type=service`, `ps`, containers |
| What starts by itself? | Enabled services, timers, crontabs of **all** users, `/etc/cron.*`, `at` |
| What was installed by hand? | `/opt`, `/usr/local`, home folders. Files without a package: `debsums -c`, `rpm -Va` |
| What was changed in `/etc`? | The same tools |
| Where is data that changes? | `find / -xdev -mtime -7 -type f`, without `/proc` and `/var/log` |
| Who logs in? | `last`, `lastlog` |
| Certificates, licenses, hardware keys? | Ask, and look for dates |

And the things that happen once a quarter. So look into logs of one year, if they exist.

## F. Moving

| Forgotten | Found out |
|---|---|
| The address is written into other systems | Log of the **old** one after the move |
| Firewall at a partner | The transfer fails at night |
| Time zone, language, character set | Dates and accents are wrong |
| User numbers differ | Files belong to somebody else. `rsync --numeric-ids` only if both sides fit |
| A program is bound to the hardware | License error |
| Mails from the server | Nobody gets them, and nobody notices |

Keep the old one switched off for some weeks, and not deleted. With a date.

## G. It was broken into

Signs: new users or keys, unknown services, strange timers, connections to unknown places, changed programs (`rpm -Va`, `debsums`).

Do not clean it. You will not find everything. Take it off the network, keep it as evidence, call `security-incident`, and build a **new** one from code. That is where step 3 pays for itself.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

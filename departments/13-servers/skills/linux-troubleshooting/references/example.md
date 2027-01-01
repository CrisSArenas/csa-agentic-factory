# Example: the disk is full, and it is not

*Made up. The arithmetic is real.*

## 1. Saturday, 7:12

> "The shop shows errors. Somebody has already restarted it. It worked for ten minutes."

```
$ python3 scripts/linux_look.py
HIGH    disk /         100% full, 0.0 of 98.3 GB free
ok      processor      pressure 2%
ok      memory         41% available
ok      disk wait      pressure 3%
```

## 2. What is large?

```
$ du -xh / --max-depth=1 | sort -h | tail -4
3.1G    /usr
6.0G    /home
9.2G    /var
19G     /
```

`du` finds 19 GB. `df` says 98 GB. **79 GB are missing.**

| Theory | If true, I would see | Found |
|---|---|---|
| Hidden under a mounted folder | Files in `/data`, when it is not mounted | No |
| Deleted, and still open | `lsof +L1` shows them | **Yes** |

```
$ lsof +L1 | sort -k7 -n | tail -1
shop  2210  app  4w  REG  253,0  84825604096  0  /var/log/shop/debug.log (deleted)
```

84,825,604,096 bytes / 1024^3 = 79.0 GB. There it is.

## 3. The story

The history of a colleague, 6:50: `rm /var/log/shop/debug.log`. He had found the large file, and deleted it. Quite logical. But the program still had it open. So the space stayed used, and nobody could see the file anymore.

Why "ten minutes"? The restart closed the file. 79 GB were free at once. And then it began again, with the same speed.

## 4. How quickly does it fill?

```
$ ls -l /proc/2210/fd/4 ; sleep 60 ; ls -l ...
```

In 60 seconds: 131 MB. So 79 GB need 79 x 1024 / 131 = 617 minutes, or **10 hours**. And the program was restarted on Friday at about 21:00, for a release. That fits exactly.

But then "ten minutes" does not fit! We look again: the first restart today was not a restart. The script of the colleague had stopped it and started it, and the start failed: port still in use. The **old** process continued to run. So nothing was freed at all. For ten minutes, the shop lived from 1.3 GB that the colleague had deleted somewhere else (1.3 x 1024 / 131 = 10 minutes).

Without this calculation, we would have believed a wrong story.

## 5. Now

With a yes from the owner, and without a restart:

```
$ : > /proc/2210/fd/4
```

This empties the file through the open door. `df`: 20% used. 7:31, the shop works. Nobody lost a cart.

## 6. Why 131 MB a minute?

The release of Friday: `LOG_LEVEL=debug`. It had been forgotten after a test. Each request writes 40 KB. Back to `info`: 0.4 MB a minute.

And the rotation of logs had `rotate 7`, `daily`, no size. In one day, 184 GB would have come together, on a disk with 98.

## 7. What stays

| Cause | Repair | Tested |
|---|---|---|
| Debug in production | The start refuses `debug`, unless a second variable with an end time is set | Yes |
| Rotation only by day | `maxsize 500M`, checked each hour, with `copytruncate`, because the program cannot open it again | Filled by hand: turned after 500 MB |
| Logs on the disk of the system | `/var/log` gets its own 20 GB. If it is full, logs are missing, and the shop lives | |
| The alert came at 95% | Now: "full in less than 24 hours at this speed" | With this speed, it would have come on Friday at 21:20 |

The alert by **speed** is the best of them. 95% of a slowly filling disk are two months. 30% of a quickly filling one are seven hours.

## The report

> **Cause:** a release set the log level to debug. 131 MB a minute filled the disk in 10 hours.
> **Made worse:** the open file was deleted, so the space stayed used and became invisible.
> **Down:** 6:41 to 7:31. **Lost:** nothing.
> **Not checked:** whether the debug log contained customer data. That is the first task on Monday.

## What to notice

- `df` and `du` disagree: then a deleted file is open, or something is hidden.
- A number that does not fit the story is a present. Follow it.
- The last line of the report became important. There were addresses in the log.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# When it does not run, or gets out

## Does not run inside

| Sign | Cause | Remedy |
|---|---|---|
| "Read-only file system" | Program writes into the system | `--tmpfs` for this place, or a setting of the program |
| "Permission denied" on own files | Number of the user is different | Same number, or build the image with it |
| Package cannot be loaded | Address not on the list | Look in the log of the proxy, add exactly this, or build it into the image |
| Certificate unknown | Proxy or company certificate | Own root into the image. Do **not** switch off checking |
| Killed, code 137 | Memory | Higher limit, or find the leak |
| Browser does not start | Needs rights, or its own sandbox | Look up the image of the maker. Not `--privileged` |
| Docker in it needed | Tests start containers | Service from outside, rootless, or a virtual machine. Not the socket |
| Slow on macOS, Windows | Shared folder | Copy in, and not mount |

## It gets out

| Way | |
|---|---|
| Allowed address takes everything | Whole site allowed, where everybody has an account |
| DNS | Names as data |
| Result | Hook, `postinstall`, setting of the editor, runs at **you** |
| Log | Shown in a page, or in a terminal with control signs |
| Shared folder | Link to outside, followed by a program outside |
| Cache for packages, shared by all jobs | One plants something for the next one |
| Helper | Accepts more than thought |
| Fault in the kernel | Updates. Stronger wall for strangers' code |

## Nobody uses it

Starts in 40 seconds, editor does not work, packages are missing. Then somebody runs it "only this time" outside. Work on comfort: image ready, one command, 2 seconds.

## "It was in the sandbox"

Something has happened all the same. Ask: what was inside, what was allowed out, what came back? Then count everything inside as known to strangers, and exchange what was in there. That is the moment in which one is glad that there were no keys.

## The list grows

One address after the other, until "all of it". Once a month: which were used? Build frequent packages into the image, then the package source is not needed at all.

## Breakout trial suddenly passes

Good that it was in the pipeline. What has changed: image, version of Docker, network? Stop new jobs until it is explained.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

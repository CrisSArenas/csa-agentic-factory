# Automation failures: sign, cause, proof, repair

## A. The run stopped in the middle

Some devices have the new state, and others the old one.

1. Do not simply start it again. First a list: which one is done, half done, untouched?
2. Is the mix dangerous? For a name server: no. For two ends of a trunk: yes.
3. Forward or back? Forward if the cause is known, and the rest is safe. Otherwise back, with the stored files from before.
4. Next time: the run writes its state for each device, and can continue from there.

## B. The device said "ok", and nothing changed

| Cause | Prove | Repair |
|---|---|---|
| The command was refused, and the program did not look | Search the answer for `%`, `Invalid`, `error` | Check after each command |
| Changed in the memory, and not saved | Compare running and start configuration | Save as its own step. An alarm if both differ |
| Another program has changed it back | History of the last hours | One master for each part |
| The account may read, and not write | The log of the device | Rights, but only for this part |

## C. Differences each night, and nothing has changed

- Time, counters, order of lines, encrypted words that look different each time. Remove these lines before storing.
- Too much noise, and nobody reads the differences anymore. Then the real one is missed. So clean until silence is normal.

## D. We cut ourselves off

- The change touched the way through which the program comes: management VLAN, route, access list, login server.
- With the timer: wait. Without it: console.
- **Prevent:** a second way in for management. The order: first add the new way, test it, then take away the old one. And a list of things that may **only** be changed with the timer.

## E. All sites are down

1. Stop the run. Everywhere.
2. What changed last? Take it back, at the site with the most users first.
3. Can the program not reach them? Then it needs people with laptops. Do you have their numbers on **paper**?
4. Is the login server behind the dead network? Each device needs one local emergency account.
5. Afterwards: why did all get it at the same time? Waves are the answer, not "more care".

## F. The source of truth is not true

| Sign | What now |
|---|---|
| The list says port 12 is free, and something is there | Read the neighbors and MAC tables each night, and compare |
| People still change the device, because it is quicker | Make the right way quicker. A change in git must take minutes, and not days |
| Two places with the same information | Delete one |
| Nobody maintains it | Take only things that a program uses. What nobody uses will be wrong |

## G. Secrets

- **A password is in git.** It is used up. Change it on all devices first. Then clean the history.
- The same SNMP word since 2014 on all devices, and it is `public`. Change it today. It is a good first task for the automation.
- The automation account can do everything, and its key lies on a laptop. Secret store, an end date, and only from one machine.

## H. Versions and makers

- The same command gives another output after an update. Tests with stored examples for **each** version.
- A template for three makers full of `if`. Better: common data, and one template for each maker.
- The update itself: first read the notes, first in the lab, never both of a pair, and look at the free space on the device before you copy.

## I. Nobody uses it

The most common failure of all. Signs: one person, 4,000 lines, no one else dares. Begin again with the smallest thing that takes work away from a **colleague**. Ask him which one.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

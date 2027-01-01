# What makes evidence worthless

## A. It was changed

| How | Prevent |
|---|---|
| Restart | Memory gone, temporary files gone, new lines in the logs |
| "Only a quick look" in the original | Copy, checksum, original away |
| Scanner, cleaner, update | Stop everything automatic on this machine |
| Restore over it | First an image |
| Replaced by autoscaling | Take it out of the group, protection against deletion |
| Normal copying | Times and rights are lost. Image, or `tar`/`robocopy /COPYALL` with a list |

## B. Nobody can prove that it is the same

No checksum, no list, lay for a week on the desk of somebody. In court, the other side asks exactly this. And also inside of the company: "who says that you have not written this line?"

The list needs: what, from where, who, when, checksum, where it lies, to whom it was given, when it came back.

## C. It was collected, and may not be used

- Private mails, private phone, without permission.
- Secret recording, secret watching.
- Search for "everything about Mr. X", without a concrete suspicion.

So first ask: lawyer, data protection, works council. Afterwards, it cannot be healed.

## D. It was collected, and nobody can read it

Encrypted disk without its key (get it **before** switching off: BitLocker key from the directory, or from the running system). Tape without a drive. A format of a tool that no longer exists. So: try to open each thing on the same day.

## E. Wrong conclusions

| | |
|---|---|
| "The address is in country Y, so it was Y" | VPN, rented server |
| "Account X did it" | Or somebody with the token of X |
| "The file is from 2019" | Time can be set |
| "There is no line about a copy" | Was this logging switched on at all? |
| "The tool says: malware" | Look at it. And the other way round |
| "It fits so well" | Look for what does not fit |

## F. Too much

40 TB, and nobody begins. Order: central logs and a collection of traces from all machines (some MB each) give 90% of answers. Complete images only from the most important two to five.

## G. Too late

The sign-in log goes back 30 days, and the break-in was 45 days ago. This cannot be repaired in this case. But it is the cheapest task of the review: `security-logging`.

## H. The collector was seen

If the attacker is still inside, he may see your login, your tool, your ticket. Work from the host, from the cloud, from central logs. Not from the affected machine. And no case name like "hack server 3" in the common calendar.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# What only looks safe, and what breaks

## A. Walls with holes

| On paper | Really |
|---|---|
| "Halls are apart" | One computer has two network cards. Or a remote tool of the maker |
| "Only the backup server may" | And its account is administrator of the domain |
| VLAN | No rule between them: the switch sends everything |
| Rules are strict | For IPv4. IPv6 goes through |
| Guests only to the internet | And from there to the public address of the VPN page, without limits |
| "Nobody knows this address" | Found in seconds |
| Access over a jump computer | Everybody is administrator on it |

So always try it. Table, date, who.

## B. The edge device itself

Firewall or VPN with a hole: then the wall is the door. Look: version, end of support, local accounts, was something changed that nobody did, connections **from** the device into the inside. No logs from it: blind exactly there. Plan for replacing it within a day.

## C. After cutting, something is down

| What | When |
|---|---|
| Printing | At once |
| Login on old devices: another controller, over another port | The next morning |
| Backup | At night |
| Job at month end | Three weeks later |
| License server | After 30 days |
| Time | Slowly |

So: log mode over a month end, and "refused" ones looked at each day for four weeks.

## D. The review did harm

A scan stopped a label printer, a heart monitor, a press. Scan slowly, few ports, not there. The sensor was put into the line, and not beside it, and died: everything was down. Mirror port or tap.

## E. Report without an effect

"Segmentation recommended." Since 2018. Better: one picture with red lines from one laptop to the backup. And the smallest first step, with days and a name.

## F. Everything encrypted, so we see nothing

One sees: who with whom, how much, when, which name, which certificate, which kind of program (fingerprint). Regular small talk with a new name is visible. Breaking up TLS in the middle: costs trust, breaks programs, makes a new target. Mostly the EDR on the machine is the better place.

## G. Shadow

Own router under the desk, mobile stick in the hall, a cloud tunnel by a developer (`ngrok`, `cloudflared`). Look at: DNS for such services, new MAC addresses, Wi-Fi scan. Then ask **why**. Mostly the official way took six weeks.

## H. Suppliers

"Needs access day and night, without a second factor, otherwise no warranty." Look into the contract. Offer: jump computer, opened by a call, recording. Most agree, when they hear that others do it like this.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

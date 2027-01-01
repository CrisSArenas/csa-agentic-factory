# Example: nine hours on paper

*Made up. The arithmetic is real.*

## 1. The plan

A company with 220 people, 46 servers, 31 TB. In the handbook: "Recovery after a total loss: 9 hours." The report each morning: 46 of 46 green. The insurance asks for a proof.

So we do it: an empty rack, a printed handbook, and two people who did not write it. Rule: **everything else is gone.** No wiki, no password program, no domain.

## 2. The first day

| Time | |
|---|---|
| 8:00 | Start |
| 8:20 | Backup server must be installed first. Where is the installation file? On the file server that no longer exists. Download: 40 min |
| 9:30 | License key? In the mail. Mail is down. Telephone to the maker: 1 h 50 min |
| 11:30 | The catalog of the backups must be built new, because it was on the backup server. 6 h 10 min |
| 17:40 | It asks for the password of the encryption. Who knows it? |
| 18:30 | It is in the password program. That runs on server 17. Server 17 is in the encrypted backup |

**The key was inside of the box.**

At 18:45 we stop the clock. A colleague has an export on his private laptop. In reality, this would have been the end: 31 TB of random numbers. He should not have had it. It would have saved the company.

## 3. The second try, with the key

| | Planned | Real |
|---|---|---|
| Backup system ready | 1 h | 10 h 45 min |
| Domain, DNS | 1 h | 5 h |
| Databases, 4 TB | 2 h | 11 h |
| Files, 27 TB | 5 h | 75 h |
| **Sum** | 9 h | 101 h 45 min |

More than **4 days**.

Why 75 hours for the files? The plan calculated with the speed on the label of the network: 27 TB / 5 h = 1,500 MB/s. Really: 27,000,000 MB / 270,000 s = 100 MB/s. One network card with 1 Gbit/s. In the cable, in the switch, in all diagrams, and in nobody's calculation.

## 4. And the 46 green ones?

| | |
|---|---|
| Came back and worked | 41 |
| Empty data disk, added in 2025 and never in the backup | 2 |
| Database not consistent: copied as files while running | 1 |
| Started, and wanted a license server that no longer exists | 1 |
| Nobody knows what it does, and it worked | 1 |
| **Sum** | 46 |

## 5. What we changed

| # | Change | Cost |
|---|---|---|
| 1 | Encryption password in two sealed envelopes: safe, and bank | 0 |
| 2 | A box: installation files, licenses, printed page, telephone list, a laptop outside of the domain. Checked each quarter | 900 |
| 3 | Copy of the catalog beside the backups | 0 |
| 4 | 10 Gbit/s between storage and hosts | 3,800 |
| 5 | Order: files of the last 90 days first. That is 1.9 TB | 0 |
| 6 | A second copy in another cloud account, locked for 60 days | 260 each month |
| 7 | Each night: list of all disks against list of the backup | A script |

Number 5 was the cheapest, and had the largest effect. 92% of the files had not been opened for a year.

## 6. Three months later

Other two people, same rule.

| | First | Second |
|---|---|---|
| Backup system ready | 10 h 45 min | 1 h 20 min |
| Domain, DNS | 5 h | 2 h 10 min |
| Databases | 11 h | 3 h 30 min |
| Files of the last 90 days | | 1 h |
| **People can work** | 101 h 45 min | **8 h** |
| The rest of the files, in the background | | 14 h more |

1 h 20 + 2 h 10 + 3 h 30 + 1 h = 8 h. In the handbook it now says: "People can work after 12 hours, everything is there after 2 days." With the date of the last test beside it.

And the test for attackers: with the administrator of the domain, we tried to delete all backups. The ones in the house: gone in two minutes. The locked ones: refused. That was a very quiet moment in the room.

## What to notice

- 46 green lights, and the company would not have come back.
- The plan was wrong by a factor of 11, and nobody had lied. Nobody had tried.
- The printed page became better in one day than in five years of writing.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

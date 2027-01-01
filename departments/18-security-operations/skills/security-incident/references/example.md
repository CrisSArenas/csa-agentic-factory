# Example: one mailbox, and what hung on it

*Made up. The arithmetic is real.*

## 1. Tuesday, 9:14

A customer calls accounting: "You have a new bank account? That seemed strange to me." The mail came from Karin's **real** mailbox. She has not written it.

First reflex in IT: "New password for Karin, done." It would have been the end of the search, and not of the attack.

## 2. First half hour

| UTC | |
|---|---|
| 8:14 | Call. Lead: Omar. Writer: Lea. They talk by telephone, and **not** by mail |
| 8:20 | Is money on the way? The customer has not paid. Who else got such a mail? |
| 8:31 | Logs of sign-ins are kept for only 30 days: exported, checksum written down |
| 8:40 | In Karin's mailbox: a rule, name ".", moves mails with "bank", "invoice", "IBAN" into the folder "RSS". Saved, **not** yet deleted |

Not yet: if the rule goes away, the other side knows.

## 3. Since when, from where?

Sign-ins of Karin: for 23 days, in addition from an address at a hosting company. With a right second factor. How? At the first time: **device code flow**. She had typed in a code on the real page of the provider, in a "meeting invitation". She remembers.

So the token was stolen with the help of the real login. A new password alone would have ended nothing.

## 4. The same address, everybody

| Account | Since | What |
|---|---|---|
| Karin, accounting | 23 days | Read 1,900 mails, rule, 4 mails sent |
| Jens, sales | 20 days | Read 310 mails |
| `scan-service` | **11 days** | 0 mails. But: consent for an app "Backup Pro", may read **all** mailboxes |

The third one is the real find. Jens is administrator for the telephone system, and there was the password of `scan-service` in a note in his mailbox. This account was allowed to give consent for apps. Since then, the attacker needs neither Karin nor Jens.

With a new password for Karin, the app would have gone on reading. All 240 mailboxes.

## 5. The cut, 11:30

Prepared as a list with names and minutes:

| Minute | | Who |
|---|---|---|
| 0 | App "Backup Pro": off, tokens away | Omar |
| 0 | Karin, Jens, `scan-service`: closed, sessions ended | Mia |
| 1 | Address blocked, device code flow forbidden for all | Mia |
| 3 | Rules saved and deleted | Lea |
| 10 | Second factors of all three made new, in person | |
| 30 | Is somebody trying? Yes: 11:47, 14 failed sign-ins for `scan-service` | |

## 6. What was taken?

Log of the app: 61,000 mails from 9 mailboxes, all of management and accounting. In them: offers, contracts, 340 applications with CVs. So personal data.

10:05 was the moment when that was probable. The clock for the authority: 72 hours, until Friday 10:05. Reported on Wednesday, 16:00, with "number of people: about 340 to 2,000, we are counting". Lawyer and insurance: Tuesday, 12:00.

Money: 4 mails with the false account. Two customers had paid: 18,400 and 7,950. Bank called at 9:40: the first one came back (it was two days old), the second one was gone.

## 7. What made it possible, and what made it large?

| | Repair |
|---|---|
| Device code flow was allowed for everybody, nobody needed it | Forbidden. One setting |
| Each account may give consent for apps | Only administrators, after a request |
| `scan-service`: password since 2019, in a note, no second factor | Gone. Managed identity |
| Nobody looked at new rules and apps | Two detection rules, alarm within minutes |
| Changed bank details by mail | Call to the known number. At **both** sides: written to all customers |

Each of the first four would have stopped it. Cost of all five: three days of work.

## 8. 30 days later

Watched: no further attempt with success. 9 people with CVs have written, all got an answer. One of the two rules rang once: a colleague had really installed an app for backups. Asked for, refused, friendly.

## What to notice

- The obvious repair would have left the largest door open.
- The same address, asked for **all** accounts, showed it.
- They waited two hours with the cut, so that everything ended in the same minute.
- The customer who called got a present. That call was worth more than each tool.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: website, mail and DNS move at the same time

*Made up. The arithmetic is real. Names and addresses are from ranges for documents.*

## 1. The plan of the agency

"On Friday evening, we change the name servers to the new provider. Website and mail are then new too."

Three changes at once, at the start of a weekend. If mail fails on Saturday: is it the DNS, the records or the mail system?

## 2. What is there

An export of the zone at the old provider: 41 records. But does the export show everything? We also ask the log of questions, and look for names in the public lists of certificates:

| Found | Number |
|---|---|
| In the export | 41 |
| Needed, and known to the agency | 9 |
| **Needed, and not known to the agency** | 11 |
| Old, without a use | 21 |

Among the 11: two DKIM records, `_dmarc`, the login of the accounting system, the record for the telephone system, and `vpn`.

Among the 21 old ones: `promo2022`, a CNAME to a cloud service that no longer exists. It could have been taken over by anyone. Deleted the same day.

## 3. Three steps, and not one

| Step | What changes | What stays |
|---|---|---|
| A, Tuesday | Only the DNS provider. The new zone is an exact copy | Website and mail |
| B, Thursday | Only the website | |
| C, the Tuesday after | Only the mail | |

Each step has one possible cause, if something fails.

## 4. Step A

| When | Action |
|---|---|
| Sunday | TTL of the name servers at the registrar: 172,800 seconds (2 days). We cannot change that. So both providers must answer the same for at least 2 days |
| Sunday | DNSSEC is on. Delete the DS record at the registrar, and wait for its TTL (1 day) |
| Monday | New zone: 20 records. A script asks both providers for all names, and compares. Two differences: a missing dot in an MX record. At the new provider, it had become `mail.example.com.example.com` |
| Tuesday, 10:00 | Name servers changed at the registrar |
| Tuesday to Friday | Both zones are the same. Changes are made in both. The old one gets fewer questions each hour |
| Friday | The old one gets 0.3% of the questions. All from two addresses: a partner with fixed settings. We called |
| Monday | DNSSEC on again, with keys of the new provider. Old zone off |

The comparison by script found the dot. Without it, all mail would have been lost from Tuesday on.

## 5. Step B, the website

TTL for `www` was 86,400. On Tuesday, it was set to 300. From Wednesday 10:00 on, nobody remembers the old one for longer than 5 minutes.

Test before the change:

```
curl --resolve www.example.com:443:203.0.113.80 https://www.example.com/
```

Certificate, pages, login: good. Change on Thursday at 10:00. At 10:05, 97% of the visitors are on the new one. The rest within an hour. The old server stays on until Monday.

## 6. Step C, mail

MX with a TTL of 300 since Sunday. New mail system: its SPF and DKIM are added **before** the change, and the old ones stay for two weeks. So mails from both systems are valid in between.

Test mail to three large providers: SPF, DKIM and DMARC pass.

What nobody had thought of: the **printer** on floor 2 sends scans as mail, directly to the old server. Found on Wednesday, in the log of the old one.

## 7. After the move

- Zone in git, with review. The check refuses a name without a comment
- `p=none` -> the reports showed two more senders -> after 5 weeks `p=quarantine` -> after 9 weeks `p=reject`
- The registrar has a second factor, two people, and a mail address in another domain

## What to notice

- The agency knew 9 of 20 needed records. The export and the log knew the rest.
- Asking both sides by script costs 20 minutes, and found the one dot.
- Nobody worked on a weekend.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

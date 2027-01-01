# Example: 340 people, one VPN, and a supplier

*Made up. The arithmetic is real.*

## 1. How it began

At night, an alarm: the account of a supplier logs in from a country where he has no office. The VPN has no second factor for external people. The account can reach **everything**, like all 340 staff.

It was stopped after 14 minutes. Nothing was taken, as far as the logs show. The question of the management: "What would have been possible?"

Answer, drawn on one page: from any VPN account to 412 servers, 3 backup systems, and the management of the firewalls.

## 2. First week: little money, much effect

| Step | Effort | Effect |
|---|---|---|
| Second factor for **all** accounts, also external ones | 2 days | A stolen password alone is useless |
| 61 external accounts looked through. 44 switched off | 1 day | Nobody complained |
| Three groups instead of one: staff, finance, administration | 3 days | Staff reach 9 services, and not 412 servers |
| Backup and management only for administration | 1 day | The worst arrow on the page is gone |

Where did the 9 come from? From the firewall log of 30 days: 97% of all VPN connections went to 9 services.

So within seven days, without a new product, the largest part of the risk was gone.

## 3. The list of applications

| Kind | Number | Way |
|---|---|---|
| Web applications in the cloud, with the company login | 18 | Need no VPN at all. People had connected out of habit |
| Inner web applications | 11 | Access by identity |
| Old program with its own port, 25 people in accounting | 1 | Stays in the VPN for now |
| Administration (SSH, remote desktop) | many | Access by identity, for some hours, recorded |
| Supplier for the heating | 1 | A page in the browser with one machine |

## 4. The order

1. **The wiki:** everybody uses it, and nobody dies if it fails. 340 people learn the new way in a week. Questions: 23, and 15 of them about the same word in the login window. It was changed.
2. **Administration:** 9 people, the largest danger.
3. **The other 10,** two each week.
4. **The supplier.** Access for 4 hours, opened by the house technician. Since then, he was there 5 times.

For each application: move it, wait two weeks, then **close** the way through the VPN. In week 9, the log showed 6 people who still used the old way to the wiki. They had old bookmarks.

## 5. What did not work

- The old accounting program sends traffic that the new system does not understand. Three days of tries, and then a clear decision: it stays in the VPN, in its own group with 25 people, until it is replaced next year. Date in the calendar.
- Two people without a company phone refused the app for the second factor. They got a small key for 25 each.

## 6. After four months

| | Before | After |
|---|---|---|
| People with VPN | 340 + 61 | 25 |
| Servers that an average account can reach | 412 | 0. It opens applications |
| External accounts, permanent | 61 | 0 |
| Load on the line of headquarters, midday | 84% | 31% |
| Time until somebody who leaves has lost everything | "some days" | 20 minutes, measured with three people |

The load went down because video and cloud no longer travel through headquarters.

## 7. The emergency

Once, the access service was down for 40 minutes. Nobody could open the inner applications. For this case, there is now a small VPN for 6 people of the operation, switched off by default. Tested each quarter.

## What to notice

- The first week brought more than the four months after it. Second factor, groups, cleaning up.
- The log said that 340 people needed 9 services.
- Each move ends with closing the old door.
- One old program was not a reason to stop, and not a reason to lie about it. It has a date.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

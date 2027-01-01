# Example: the fast line to the cloud was asleep for two months

*Made up. Addresses are from ranges for private use. The arithmetic is real.*

## 1. The complaint

> "Since November, the copy to the cloud needs 7 hours. Before, it was one and a half. The line has 1 Gbit/s."

There is a private line with 1 Gbit/s, and a VPN over the internet as the reserve. The monitoring shows both in green.

## 2. Arithmetic first

600 GB in 7 hours: 600 x 8 = 4,800 Gbit / 25,200 s = **190 Mbit/s**. That is about what the VPN can do. In 90 minutes it would be 4,800 / 5,400 = 890 Mbit/s, as it should be on the private line.

So the guess is: everything goes through the reserve.

## 3. Ask for one address, on both sides

**On our router**, for the server 10.32.40.10:

```
10.32.40.0/22   via vpn-tunnel1      BGP
10.32.0.0/14    via private line     BGP, local preference 200
```

There it is. The VPN announces a **more exact** route. The /22 beats the /14. Local preference is never asked, because it only decides between routes of the same length.

**In the cloud**, the way back to 10.64.0.0/20: over the private line. So there and back were on different ways too. That our firewall did not stop this was luck: both lines end on the same pair.

## 4. Since when, and why?

The history of the configuration in git: on 3 November, a colleague added the /22 as a static route to the VPN, for a test. The VPN device tells all its static routes to everybody.

Nobody made a big mistake. A test was not cleaned up, and no alarm exists for "the reserve is in use".

## 5. Options

| Option | For | Against |
|---|---|---|
| Remove the /22 | Repairs the cause | Is anybody using it? |
| Announce a /22 on the private line too | Quick | Two exact routes now, and the table grows with each repair |
| Filter: the VPN may announce **only** the /14 | This mistake becomes impossible | |

Who uses it? Only the copy. We take 1 and 3.

## 6. The change, Thursday 18:30

| Step | Result |
|---|---|
| Saved: 6 routes from the private line, 7 from the VPN | |
| `commit confirmed 5`: goes back after 5 minutes by itself | |
| Filter on the VPN neighbor | VPN 7 -> 6 routes |
| The route for 10.32.40.10 | Now over the private line |
| A new connection to three systems, in both directions | Good |
| Confirmed after 3 minutes | |

## 7. The test that was missing

Main line off for two minutes: after 1.1 seconds (BFD), the traffic goes through the VPN. Main line on: back after 40 seconds. Both are fine.

## 8. Result

| | Before | After |
|---|---|---|
| Copy of 600 GB | 7 h | 1 h 31 min |
| Traffic on the private line | 2 Mbit/s | up to 890 Mbit/s |
| Traffic on the VPN | 190 Mbit/s | below 1 Mbit/s |

New alarms:

- More than 10 Mbit/s on the reserve for 10 minutes
- The number of routes of a neighbor changes by more than 10%

## What to notice

- "Both are green" said that the lines are alive. Nobody had asked which one is **used**.
- The arithmetic pointed to the VPN before the first command.
- The most exact route wins against all preferences. That one sentence was the whole fault.
- The private line had cost money for two months, for 2 Mbit/s.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

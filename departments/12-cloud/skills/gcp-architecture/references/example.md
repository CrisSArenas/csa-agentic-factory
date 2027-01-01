# Example: photos from 9,000 construction sites

*Made up. Prices are made up. The arithmetic is real.*

## 1. The wish

Construction managers send photos with their phone. The system shall recognize the kind of work, show them on a map, and make a report each week. Nine people in the company, two of them developers.

## 2. Numbers

| | |
|---|---|
| Sites, photos for each a day | 9,000 x 12 = 108,000 |
| Size | 4 MB, so 432 GB a day |
| When | 70% between 15:30 and 17:30: 75,600 in 7,200 s = **10.5 a second** |
| Kept | 5 years: 432 GB x 250 days x 5 = 540 TB |
| May be late | Recognition: an hour. Upload: never lose one |
| Budget | 9,000 a month |

Two numbers decide: 540 TB, and "never lose one".

## 3. First picture, and what was wrong

```
Phone -> Cloud Run (takes the photo, 4 MB) -> Cloud Storage -> recognition -> database
```

10.5 photos a second with bad mobile network on a construction site: an upload lasts up to 60 seconds. So 630 at once, which only **wait**. And if it breaks off at 95%, everything begins again.

Better: the phone asks for permission (a signed address, valid for 15 minutes), and sends **directly** to Cloud Storage, in parts that can be continued.

```
Phone -> Cloud Run: "may I?"   5 ms           -> signed address
Phone -> Cloud Storage directly, can continue
Cloud Storage -> Eventarc / Pub/Sub -> Cloud Run worker: small pictures, recognition
                                    -> Cloud SQL: place, kind, time
Weekly: Cloud Run job -> report
```

## 4. Choices

| Box | Chosen | Not chosen |
|---|---|---|
| Program | Cloud Run | GKE: two developers |
| Data | Cloud SQL PostgreSQL with PostGIS, high availability | Firestore: map and reports need sums and places |
| Recognition | A ready-made model over its API, in groups | Own model: later, if 100,000 corrected photos exist |
| Limit | At most 20 copies x 4 connections = 80 of 200 | |
| Region | One | The photos are dual-region: they are the only thing that cannot come back |

## 5. The price of 540 TB

Most of it is storage. Who looks at a photo after 90 days? In the test group: 0.4%.

| Age | Class | Price for a TB and month (made up) |
|---|---|---|
| 0 to 90 days | Standard | 24 |
| 90 days to a year | Nearline | 13 |
| older | Archive | 2 |

In the fifth year: 90 calendar days are about 62 working days = 27 TB x 24 = 648. Up to a year: 188 working days = 81 TB x 13 = 1,053. Four years before: 432 TB x 2 = 864. Together **2,565** instead of 540 x 24 = 12,960.

With 0.4% reading from the archive, the price for getting them is below 30 a month.

And: photos do not need 4 MB. The phone makes them 1.5 MB, without a visible difference at this size. Then everything is 2.7 times smaller.

## 6. What if?

| What | Seen | Tried |
|---|---|---|
| Recognition is down | Photos there, without a kind. Queue grows, later it catches up | Off for 3 hours: 40,000 waited, ready after 50 min |
| The same message twice | Nothing. The name of the photo is the key | Yes, sent 1,000 twice |
| Database switches | 50 s without a map. Uploads go on | Yes. **Fault found:** the program kept dead connections for 8 minutes. Now it checks them |
| Somebody deletes the bucket | | Not possible: 30 days of soft delete, and a retention rule |

## 7. After six months

| | |
|---|---|
| Photos lost | 0 |
| Most copies at once | 9 |
| Month | 3,900, and 2,100 of it is the recognition |
| Largest surprise | 6% of photos show faces. Now they are blurred before storing. Nobody had asked the person for data protection at the beginning |

## What to notice

- The phone sends directly to the storage. This one line removed the largest box.
- The price was storage, and it was decided by the age.
- The switch of the database worked. The program did not.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

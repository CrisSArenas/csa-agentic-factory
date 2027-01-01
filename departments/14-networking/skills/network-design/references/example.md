# Example: a clinic with 60 people and two floors

*Made up. The arithmetic is real. Addresses are from ranges for private use.*

## 1. What they asked for

"New switches, and faster Wi-Fi."

## 2. What they needed

| Question | Answer |
|---|---|
| One hour without network? | No appointments, no X-ray pictures. About 2,500 |
| What is sensitive? | Patient data, and the X-ray device. It runs an old system without updates |
| Who talks to whom? | 11 flows, and the list took one morning |
| Who runs it? | An IT company, two hours away |

The last two lines changed the design more than the speed of the Wi-Fi.

## 3. Zones and flows

| Zone | VLAN | Addresses | May reach |
|---|---|---|---|
| Staff | 10 | 10.20.10.0/24 | Patient system 443, print server, internet |
| Patient system | 20 | 10.20.20.0/26 | Backup, updates from the maker |
| Medical devices | 30 | 10.20.30.0/26 | Only the picture server, one port. **No internet** |
| Voice | 40 | 10.20.40.0/25 | Telephone provider |
| Guests | 50 | 192.168.50.0/24 | Internet only |
| Management | 99 | 10.20.99.0/27 | Nothing starts from here, except updates |

Everything not in the table is closed. That includes staff to staff.

## 4. The shape

```
provider A (fiber, street side)     provider B (mobile, antenna on the roof)
              \                       /
               firewall 1 == firewall 2          one works, one waits
                    |  \   /  |
               core switch 1 - core switch 2     one in each technical room
                 /      \      /      \
           floor 1 switches     floor 2 switches     a link to each core
```

Ideas we dropped:

| Idea | Why not |
|---|---|
| A second fiber | It comes through the same street. A digger cuts both. Mobile is slower, but truly separate |
| Routing in every switch | For two floors, nobody would be able to repair it at night |
| One Wi-Fi name for each group of staff | Three names are enough: staff, guests, devices |

## 5. Is the second way large enough?

Patient system and voice at the busiest hour: 18 Mbit/s. Mobile gives 60 in the afternoon, measured for a week. Guests and updates are closed while the clinic runs on mobile. So it fits.

## 6. Does it pay?

```
Before:  7 hours of standstill a year x 2,500 = 17,500
New:     extra cost for the second way and the second firewall: 6,900 a year
Left:    0.5 hours x 2,500 = 1,250
17,500 against 8,150 a year
```

## 7. The test, Saturday morning

A ping each 200 ms from a laptop on each floor, while somebody pulls plugs:

| What was pulled | Interruption | Goal |
|---|---|---|
| Fiber of provider A | 9 s | 30 s |
| Power of firewall 1 | 2 s | 10 s |
| Core switch 1 | 1 s | 10 s |
| Link of one floor switch | 0 s | 10 s |
| Power strip in room 1 | **floor 1 dead** | |

The last one was not planned. Both core switches were fine. But the floor switch hung on a strip without the battery. An electrician needed 20 minutes. On a Monday, this would have been the first real failure.

Then the tests as a guest and from the X-ray zone: 10 inner addresses, IPv4 and IPv6. All closed, except one: the web page of a printer answered over IPv6. Closed too.

## 8. What the clinic has now

- Three pictures on the inside of the cabinet door, and in git
- A test day, twice a year, with the same table
- A mobile router for the IT company, so that they can get in when the network is down

## What to notice

- The question was about switches. The answer was a table with 11 flows.
- "Two providers" had to mean two **ways**.
- The test found two faults that no drawing had shown.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

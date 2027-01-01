# Example: 86 switches, and a password from 2015

*Made up. The arithmetic is real.*

## 1. The start

86 switches, 4 firewalls, 12 sites, 3 people. No backup, except "on Marek's laptop, from spring". The wish of the boss: "Full automation by summer." The wish of the three: less work at night.

## 2. Week 1: reading

A ready tool stores all configurations each night, without passwords. On the first morning: 81 of 90 devices. Nine could not be reached:

| Reason | Devices |
|---|---|
| Wrong password, nobody knows it | 5 |
| Does not exist anymore | 3 |
| Is there, and was in no list | 1 (found through the neighbors. It stands in a cleaning room) |

One week, no change, and already three surprises.

## 3. Week 2: five rules

```json
{
  "must": ["ntp server 10.20.99.5", "ntp server 10.20.99.6", "logging host 10.20.99.7"],
  "forbidden": ["transport input telnet", "snmp-server community public"],
  "interfaces": [{"if_contains": "switchport mode access", "must": ["spanning-tree bpduguard enable"]}]
}
```

```
$ python scripts/config_check.py rules.json configs/
```

| Finding | Devices |
|---|---|
| `community public` | 31 |
| Telnet | 12 |
| Only one time server, or none | 44 |
| Access ports without BPDU guard | 67 devices, 1,912 ports |
| Everything right | 9 |

The 31 with `public` are a hole since 2015: anyone in the building can read the complete network.

## 4. Week 3: by hand, on purpose

On three switches, the two worst findings are repaired by hand. On the second one, the telephone system stops. It reads the switches with exactly this word. Nobody knew that.

With automation, this would have happened on 31 devices within a minute. So now there is a list: who reads what, and with which word?

## 5. Weeks 4 and 5: the first writing

Task: the new SNMP login, **beside** the old one. That can hardly break anything. Waves:

| Wave | Devices | Waited | Result |
|---|---|---|---|
| 1 | 1 in the lab | 1 h | Good |
| 2 | 1 in the warehouse | 1 day | Good |
| 3 | 5 | 1 day | One refuses: old version, other command |
| 4 | 20, one site after the other | 1 day | Good |
| 5 | 63 | | Good |

1 + 1 + 5 + 20 + 63 = 90. The one from wave 3 got its own line in the template.

After that, the systems that read were changed one by one. Then the old word was removed, again in waves. On day 34, `public` was gone.

## 6. Week 6: the near miss

A change for the VLAN list on trunks. The check in the build shows the difference for each device. For one switch it reads:

```
- switchport trunk allowed vlan 10,20,30,40
+ switchport trunk allowed vlan 50
```

The word `add` was missing in the template. A colleague saw it while reading. It would have cut off a whole site. Since then, a rule forbids this line without `add`.

So the most valuable part was not the sending. It was the readable difference.

## 7. Week 8

| | Before | After |
|---|---|---|
| Backup | One laptop | 90 of 90, each night |
| Devices that pass the five rules | 9 | 88. Two have an exception with a date |
| A new time server on all | About 2 days of typing | 40 minutes, of which 35 are waiting between waves |
| Replacing a dead switch | Half a day | 25 minutes, tried with a stopwatch |
| Changes at night by hand | Unknown | 3 in the last month, all seen the next morning |

"Full automation" does not exist, and nobody has asked again.

## What to notice

- The first five weeks wrote almost nothing, and brought the most.
- Doing it by hand first found the telephone system.
- The readable difference saved a site.
- One rule more after each mistake. That is how the check became good.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

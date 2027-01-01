# Example: each Tuesday at 9:10

*Made up. The arithmetic is real.*

## 1. The riddle

> "On Tuesdays, shortly after nine, the whole second floor has no network for about two minutes. Then it comes back by itself. Since five weeks."

The colleagues had already replaced the floor switch. Two weeks later, the new one did the same.

## 2. Narrow it down

| Question | Answer |
|---|---|
| Everything, or one VLAN? | Everything on this floor. Others are fine |
| The switch itself? | It stays on. Its uptime is 19 days |
| What happens on Tuesdays at nine? | The team meeting in room 2.14 |

The third question came from a person who does not work with networks. It was the best one.

## 3. What the switch remembers

The log of last Tuesday:

```
09:08:41  port 31 up
09:08:42  MAC 00:11:22:aa:bb:cc is flapping between port 31 and port 32
09:08:42  storm control: port 31, broadcast 61%, action: none
09:08:43  CPU 99%
09:10:55  port 31 down
```

"Action: none." The switch had seen it, and it was told only to write it down.

Ports 31 and 32 are two sockets on the table in room 2.14.

## 4. Go there

On the table lies a cable with two plugs. Somebody always wants to tidy it up, and puts the loose end into the free socket. Wall to wall. When the meeting starts, somebody pulls it out to connect his laptop: after about two minutes.

## 5. Why did spanning tree not help?

On all edge ports of this floor, a filter for BPDUs had been set years ago, "because the telephones complained". It makes the switch blind for its own packets. So it could not see the loop. The replacement got a copy of the same configuration.

## 6. Options

| Option | For | Against |
|---|---|---|
| A note on the table | Free | Works until the next person who likes order |
| Switch off port 32 | One minute | One of 96 sockets |
| **All edge ports: filter away, BPDU guard on, storm control switches off at 2%** | Repairs the cause everywhere | 11 telephones must be tested |

## 7. Test and rollout

First in the lab, with the same telephone, and then in room 2.14, on Monday evening: cable from wall to wall.

| | Before | After |
|---|---|---|
| The switch notices | After 1 s, and does nothing | After 2 s, port 32 goes off |
| The floor | Dead until somebody pulls it | Nobody notices |
| Processor | 99% | 7% |

The telephones work. Their problem of years ago had been edge mode, which was missing then.

After that, all 14 floor switches, two each evening, with saved configuration and timer. Result: three other ports went off at once. Behind them were small switches under desks. Two were connected twice.

## 8. Not again

- One template for edge ports. A script compares each night, and reports differences
- An alarm for "port was switched off by BPDU guard", with the name of the room
- No automatic recovery for this reason

## What to notice

- New hardware with an old configuration has the old fault.
- The log knew it five weeks ago. Nobody had looked, and no alarm was set.
- The setting that caused it had once been the repair for something else.
- The price was five times two minutes for 80 people: 800 minutes, and one new switch for nothing.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

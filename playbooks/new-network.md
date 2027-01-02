# Playbook: build or rebuild a network

**Result:** people and systems reach what they need, everything else is closed, and someone else can understand it.

## Say this to begin

```
Use the new-network playbook for PLACE, HOW MANY PEOPLE AND DEVICES.
Must talk to each other: WHAT. Must never: WHAT. One hour without network costs: HOW MUCH.
Only read and draw for now. Nothing is changed on a device without my yes.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Who needs to reach what? | `network-design`, `network-lead` | A table: from, to, why |
| 2 | Write down what is there today | `network-architect` | Drawing and saved settings of every device |
| 3 | Plan the addresses | `ip-planning` | Room to grow, no overlap |
| 4 | Zones, routes and switches | `routing`, `switching` | Failure of one device is covered where it matters |
| 5 | Rules between the zones | `firewall-rules` | Each rule has a reason and an owner |
| 6 | Names and certificates | `dns`, `tls-certificates` | Renewal runs by itself, with an alarm |
| 7 | Access from outside | `vpn-zero-trust` | Each person, each device, second factor |
| 8 | Try it in a small part first | `network-automation` | The old settings can be put back |
| 9 | **Ask:** a time window for the change | owner | Someone is on site or can get in another way |
| 10 | Change, and check the table from step 1 | `network-troubleshooting` | Allowed works, forbidden does not |
| 11 | Second look | `network-security-review` | Nothing serious is open |

**Before each change at a distance:** make sure that you can still get in if you lock yourself out.

## The table that everything hangs on

| From | To | Service | Why | Owner |
|---|---|---|---|---|
| Staff | Shop administration | https | Daily work | Shop team |
| Cameras | Recorder | video | Security of the building | Office |
| Guests | Internet | any | Visitors | Office |
| Guests | Everything else | none | Strangers stay strangers | Office |

Twenty lines are enough for a small company. The zones, the rules and the test at the end all come from it.

## Before a change on a device that is far away

1. Save the configuration, here and on the device
2. Set a timer that brings the old one back (`commit confirmed`, or a planned reload)
3. Have a second way in that does not use this network
4. Change one thing
5. Test with a **new** connection, then confirm

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| You are locked out | The rule for yourself came too late | Wait for the timer. Without one: someone on site |
| One direction works | The way back is missing | Look at the routes on both ends |
| Large pages hang, small ones work | Packet size in a tunnel | `network-troubleshooting`, MTU |
| A floor is down after a cable was plugged in | A loop | Pull the newest cable. Then protect the ports: `switching` |
| Everything works, also what should not | Only the allowed things were tested | Test the lines with "none" too |

## What you have at the end

A drawing that fits on one page, saved settings in git, rules with reasons and owners, and a test in which the forbidden connections were refused.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

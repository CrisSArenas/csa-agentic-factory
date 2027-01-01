# Kinds of faults

## Where they mostly come from

| Sign | Look first at |
|---|---|
| Works for me, not for others | Version, settings, rights, data, language of the computer |
| Since today, nobody changed anything | Date (first of the month, clock change), certificate, full disk, foreign service, a package without a fixed version |
| Each day at the same time | Jobs, backup, restart, cache that runs out |
| Only the first time, or only the second time | Cache, leftover state, order |
| Only under load | Two at once, pools, limits |
| Only with much data | Square growth, memory, limit of pages (the 101st is missing) |
| Only for some names | Letters, length, apostrophe, empty, space at the end |
| Wrong by 1 | Edge: `<` or `<=`, beginning at 0 |
| Wrong by one hour or day | Time zone |
| Wrong by a cent | `float`, rounding too early |
| Is right, and appears wrong | Two places show it, one is old |
| After an update | List of changes, **other** packages that came along |
| Empty, without an error | An error was swallowed |
| Test green alone, red with others | Shared state, order |

## Repairs that are none

| | Why |
|---|---|
| `try: ... except: pass` | The fault goes on, without a witness |
| `if value is None: return` | Why is it empty? |
| `sleep(2)` | A race, made more seldom. It comes back on a slow day |
| "Restart each night" | |
| Longer time limit | What does it wait for? |
| Cleaning the data, and not the source | New ones tomorrow |
| Repeat until it works | Three times as much load |

Sometimes a bandage is right: to stop the pain. Then it is **called** a bandage, and has a task and a date.

## Wrong conclusions

- "After that, therefore because of that." Release at 10:00, fault at 10:05. Perhaps. Try the old version.
- The first cause that fits. Three others fit too.
- One example. Look at ten.
- "The library is broken." One time in a hundred. First search at yourself.
- "It cannot be this." Then it is quick to check.

## Flaky tests

Don't repeat until green. Run the one 100 times alone, and then with all others, in random order. Mostly: time, order, shared database, network, animation. Repair it or take it out with a task. A test that sometimes lies makes all others unbelievable.

## After the repair

- Are wrong values still in the data? Since when, how many, who is affected, may one correct them?
- Who has worked with the wrong numbers?
- Why did no test and no alarm see it? `learn`
- Take out your traces: outputs, switches, test data

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

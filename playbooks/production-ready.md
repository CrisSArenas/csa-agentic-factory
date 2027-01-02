# Playbook: ready for production

**Result:** a service can meet real users: it can be watched, restored, loaded and taken back.

## Say this to begin

```
Use the production-ready playbook for SERVICE. First real users on DATE, about HOW MANY.
What may never happen: WHAT. Who is called when it breaks: NAME OR "nobody yet".
Give me a list with three groups: must, should, can wait.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | What may never happen, and how good must it be? | `slo-design`, `slo-engineer` | Two or three goals, agreed with the owner |
| 2 | Who could attack it, and how? | `threat-model` | The most harmful ways have a protection |
| 3 | Rights, network and secrets | `cloud-identity`, `firewall-rules`, `secret-sweep` | Only what is needed is open |
| 4 | Numbers, logs and alerts | `observability`, `monitoring-stack` | A made failure is noticed in minutes |
| 5 | Backups | `backup-and-restore` | Something was really restored |
| 6 | How much can it take? | `capacity-planning`, `performance` | The limit is known, in a test system |
| 7 | Break it on purpose | `failure-testing` | It fails in the way that was planned |
| 8 | Who gets up at night? | `on-call` | Every alert has a first step |
| 9 | Going out in steps | `rollout` | The way back was tried |
| 10 | **Ask:** open it for users? | owner | Yes |
| 11 | After two weeks | `learn` | Useless alerts are deleted |

**Small service?** Use steps 1, 4, 5, 9 and 10. Never leave out step 5.

**Stop and ask when** a backup cannot be restored, or when nobody wants to be on duty.

## Must, should, can wait

If time is short, this is the order. Do not go live with an open point in the first row.

| | Points |
|---|---|
| **Must** | A backup that was restored once. Rights checked on the server. No secret in the code. An alarm that reaches a person. A way back |
| **Should** | Limits against overload. Updates by machine. A page for each alarm. Errors that say little to strangers |
| **Can wait** | Several regions, a perfect dashboard, the last percent of speed |

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| "We have backups", and no one has restored one | It was never anyone's task | Today, into an empty place, with a clock |
| The alarm rings all night | Limits were guessed | Only what a person must do now may ring |
| It falls over at 200 users | A pool or a limit nobody knew | `capacity-planning`: which number is reached first? |
| One person knows how to start it | It grew | Someone else starts it, with the page only |
| The launch date comes, half is open | The list had no order | The table above. Move the date, or make the first version smaller |

## The exercise that shows the truth

On one afternoon before the launch: switch the database off in the test system, and say nothing to the person on duty except "it is your shift". How long until they notice, until they know why, until it runs again? Repair what you learn, and repeat.

## What you have at the end

Goals that the owner has signed, a restore with its time, a tried way back, a person who is called and knows what to do, and a short list of what was left for later, with dates.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

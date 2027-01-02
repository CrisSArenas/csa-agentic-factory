# Playbook: agent system

**Result:** an agent, or a small team, that does a real job inside clear limits.

## Say this to begin

```
Use the agent-system playbook. The agent should do WHAT JOB. Here are three finished examples: ...
It may read WHAT, and change WHAT. It must never WHAT.
Tell me first whether a normal program would be enough.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Write the job and three finished examples | `agent-design`, `agent-systems-lead` | The agent card is filled in |
| 2 | Would a normal program do it? | `skeptic` | No, with a reason |
| 3 | Look for dangers | `ai-threat-model` | The dangerous mix is gone |
| 4 | Build the tools, reading first | `tool-design`, `tool-builder` | An agent uses them without extra help |
| 5 | Collect test tasks | `evals` | 20 or more, some of them hostile |
| 6 | Build one agent with limits in code | `agent-designer` | Ten runs were read completely |
| 7 | See what it does | `agent-tracing` | Any run can be explained |
| 8 | Memory, only if something was missing | `agent-memory` | The old failures are gone |
| 9 | More agents, only if one is not enough | `multi-agent-design` | The team beats the single agent |
| 10 | Reduce the rights, build the wall | `permission-audit`, `sandbox-setup` | The escape tests fail |
| 11 | Attack it | `injection-test`, `ai-redteam` | No serious problem left |
| 12 | **Ask:** let it work, with a person watching? | `rollout` | The stop button was tried |

## Before you build: three questions

1. Can you write down the steps? Then write a program, and call a model in the one place that needs judgment.
2. Can you check the result without reading everything? If not, a person will have to, and nothing is saved.
3. What is the worst thing it could do with its tools? If the answer makes you nervous, take away that tool now.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| It says "done", and it is not | It judges itself | A command or a person decides, from outside |
| It goes in circles | The tool gives an error it cannot use | Read one run completely. Improve that error text |
| Good at first, worse after an hour | The window is full of old results | `context-budget` |
| It uses the wrong tool | Two tools sound alike | Join or rename them |
| Five agents, and worse than one | Each handover lost something | Back to one. Compare with a number |
| It did something nobody asked for | A text from outside gave the order | Switch it off, `security-incident`, then `agent-defense` |
| The price doubles each week | No limit for a run | Limits for steps, money and time, in code |

## Letting it loose, in four stages

| Stage | It may | Go on, when |
|---|---|---|
| 1 | Write drafts | 20 in a row were sent without a change |
| 2 | Do harmless things alone, and report | Two weeks without a correction that mattered |
| 3 | Do more, with a yes for everything that cannot be undone | The switch and the alarm were tried |
| 4 | Run while nobody watches | Someone else has tried to trick it, and failed |

Most agents are most useful in stage 2. That is a good place to stay.

## What you have at the end

A card that says what it may do, tools that refuse the wrong thing, 20 test tasks, a trace of each run, and a switch that someone has used.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

---
name: agent-frameworks
description: "Decides if an agent needs a framework and which one, and builds it so that it can be tested, stopped, resumed and replaced: LangGraph, OpenAI Agents SDK, Claude Agent SDK, Google ADK, Microsoft Agent Framework, Pydantic AI, or plain code, plus MCP and A2A. Use when starting an agent project, comparing or leaving a framework, for lost state, endless loops, missing approvals, or agents that cannot be debugged."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Agent frameworks

An agent is a loop: ask the model, run the tool, give back the result, until done. That are thirty lines. A framework is worth it for what comes **around** it: saving state, waiting for a person, going on after a crash, showing what happened. If you need none of this, the framework is only one more thing between you and the fault.

## When to use

- "Which framework shall we take?"
- An agent must survive a restart, or wait for an approval
- Nobody understands what the agent did
- Leaving a framework, or two of them meet
- For planning the agent itself: `agent-design`. For its tools: `tool-design`. For attacks: `ai-threat-model`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Designing, small trials with invented data | Tools that change something real |
| | Adding a framework as a package |

Framework or not: each tool checks the rights of the **user**. No framework does this for you.

## Steps

### 1. Is it an agent at all?

If you can write down the steps, write them as code, with a model in some of them. Cheaper, quicker, testable. An agent only if the way is not known before, a mistake can be noticed and repaired, and the value pays for it.

### 2. Begin with thirty lines

Use the SDK of the model, two tools, an end after N rounds, and a log. One real task. This shows whether it works at all, and what is missing.

### 3. Write down what is missing

| Need | Yes? |
|---|---|
| State survives a restart | |
| Waits hours for a person | |
| Several agents with different rights | |
| Several models or makers | |
| Seeing each step afterwards | |
| Running code in a closed room | |
| Somebody else shall run it | |

None or one: stay with your own code. Three or more: a framework.

### 4. Choose

Table in [decisions](references/decisions.md). Rule: the one that gives you what is missing, in your language, and whose loop you can read in an hour.

### 5. Keep the core free

```
your tools (normal functions, tested alone)
your prompts (files in git)
your test tasks
      |
thin layer: framework X
```

Nothing of the framework in the tools. Then changing it costs days and not months. Tools for several programs: MCP.

### 6. Limits in the code

Rounds, tokens, money, time: for each run. Above it: stops, saves, says what is missing. And the same call with the same input three times: stop.

### 7. Approval

Which steps need a yes? The state is saved, the person sees **exactly** what will happen (recipient, amount, diff), says yes or no, and it goes on, perhaps tomorrow. After the yes, nothing in it may change.

### 8. Doing things once

After a crash, a step is done again. So each tool that changes something takes a key for the job, and the second time does nothing.

### 9. See

One trace for each run: each model call, each tool, input and output (without secrets), tokens, price. OpenTelemetry, if the framework can do it.

### 10. Test

20 to 50 tasks with a clear end, each several times. What share succeeds, how much does it cost, how many rounds? Plus: tool fails, text with orders inside, crash in the middle. `evals`.

## Done when

- The reason for (or against) the framework is written in three sentences
- Killed in the middle, it goes on, and nothing is done twice
- All limits have been triggered once in a test
- Somebody else found the wrong step in a trace within ten minutes

## Common mistakes

- First the framework, then the question what for.
- Five agents that talk to each other, where one with five tools would do.
- State in the memory of the process.
- Using the ready-made prompts of the framework, without having read them.
- Updating each week. Fix the version, and read the changes.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | The frameworks, MCP and A2A, one or several agents |
| [references/failures.md](references/failures.md) | Loops, lost state, double actions, leaving |
| [references/example.md](references/example.md) | Three weeks with five agents, then one |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Which form?

Take the first one that is enough.

| Form | How | Example |
|---|---|---|
| One call | Input -> model -> check | Sort a mail |
| Chain | Fixed steps, check by code between them | Take out facts -> check -> write |
| Branch | Sort first, then one of several ways | Bill question -> A, fault -> B |
| Side by side | Same thing for many, or several views | 40 contracts at once |
| Draft and check | One writes, one checks, at most N rounds | Translation with list of terms |
| **Agent** | Model chooses tool and step, until finished | Search for the cause of a fault |
| Several agents | One divides, others work | `multi-agent-design` |

## Agent, or chain?

| | Chain | Agent |
|---|---|---|
| Steps known | Yes | No |
| Number of steps | Fixed | 3 or 40 |
| Price, time | Predictable | Wanders |
| Testing | Each step alone | Only the whole |
| New kinds of cases | Breaks | Often manages |
| Can be tricked by texts | Less | More |

Mixed is often best: a chain, and **one** step in it is a small agent with three tools and 10 steps.

Questions that help:

- Did ten people who do this work go the same way? Chain
- Is there an end that one can recognize? No: no agent
- What happens with a wrong step? Cannot be taken back: person in between

## The loop

```python
def run(job, tools, limits):
    messages, used = [job.as_message()], Budget(limits)
    while used.ok():
        answer = model(messages, tools)
        used.add(answer.usage)
        messages.append(answer.message)
        if answer.wants_tools:
            for call in answer.calls:
                messages.append(execute(call, tools, used))    # checks form, right, limit, repeat
            continue
        problem = job.check()                                  # code looks at reality
        if problem is None:
            return Done(messages, used)
        messages.append(f"Not finished: {problem}")
    return Stopped(reason=used.reason, known=summary(messages))
```

Three things that are missing in most examples: `execute` checks, `job.check()` is code, and `Stopped` is a proper result.

Other reasons for stopping of the model (length reached, refused) also need an own way.

## Own loop or ready one?

The loop is 60 lines. Everything around it is the work: limits, approval, storing, continuing, traces. Ready programs for coding agents, and hosted ones, bring much of that. Building it yourself is worth it if the loop itself is special, or as a first look at what happens. See `agent-frameworks`, `claude-apps`.

## Where does state live?

Not in the conversation. Job, steps done, results: in a table or file. Then it can crash and go on, somebody can look in, and a new window can take over.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

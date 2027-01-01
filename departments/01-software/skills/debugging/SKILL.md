---
name: debugging
description: "Finds the real cause of a fault before anything is changed: make it repeatable, make it small, ask what changed, write down possible causes and test them one at a time, then repair at the source and lock it with a test. Use for errors, crashes, wrong results, flaky tests, 'it worked yesterday', faults only in production, or when three repairs have not helped."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Debugging

A fault is a difference between what you believe and what is. So the work is not changing code. It is finding **which of your beliefs is wrong**. Whoever changes something before they know it has two faults afterwards: the old one, and the new belief that it is gone.

## When to use

- Something used to work, or should, and does not
- Wrong results, without an error
- "Only sometimes", "only at this customer", "only in production"
- You are tempted to "just try something"
- People are hit right now? First `incident`: make it smaller, then search

Platform known? Its skill has the usual signs: `linux-troubleshooting`, `kubernetes-troubleshooting`, `python-services` and others.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, trying in your copy, logs | Anything in production that changes something |
| | Using real data of customers for the search |

Save evidence before a restart. It takes it away.

## Steps

### 1. See it

One command that shows the fault. Run it: it must be **red**. "Sometimes"? Run it 50 times, and count. Without this command, you cannot prove a repair.

### 2. Read the message

Completely, from the first line. The first error, and not the last one. Most answers stand there.

### 3. Make it small

Take away data, settings, steps, until only the fault is left. Halve each time: does it still happen with half of the data? After ten halvings, 1,000 lines are one.

### 4. What changed?

It worked before? `git bisect` finds the change by halving: 1,000 commits in 10 steps.

```
git bisect start BAD GOOD
git bisect run ./show-fault.sh      # exit 0 = good, 1 = bad
```

Nothing in the code? Then data, time, load, settings, packages, certificate, somebody else's service.

### 5. Write down causes

Two to four. For each: **what would I see if it were true, and what if not?** The form is in [methods](references/methods.md).

### 6. Test the cheapest first

One at a time. Look, do not change: output, debugger, query. Write down the result, also the "no".

### 7. Say the cause in one sentence

"X happens, because Y, when Z." And: does it explain **everything** that was seen? Also why not always? If one thing does not fit, you are not ready.

### 8. Turn it on and off

With your explanation, you can produce the fault and take it away, on purpose. That is the proof.

### 9. Repair at the source

Where the wrong value **begins**, and not where it hurts. An `if` at the end hides it.

### 10. Lock it, and look around

A test that is red without the repair. Then search: where else is the same pattern? Did wrong data remain?

### After three tries

Stop. Your picture is wrong. Draw it new, or give it to a fresh agent, **without your theory**.

## Done when

- One sentence explains everything that was seen
- You could switch it on and off
- The new test is red without the repair, and green with it
- Same pattern and damaged data were looked for

## Common mistakes

- Changing three things at once. "Now it works." Which one was it?
- Catching the error, so that it is no longer visible.
- "It has solved itself." It has hidden.
- Searching where there is light: in the code that one knows.
- Believing the report: "I have changed nothing."

## Files

| Open | When |
|---|---|
| [references/methods.md](references/methods.md) | You do not know how to go on |
| [references/failures.md](references/failures.md) | Kinds of faults, and where they mostly come from |
| [references/tools.md](references/tools.md) | Commands for your language, git, services |
| [references/example.md](references/example.md) | Wrong by one cent, on some days |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# What agents do wrong

First read the trace. Find the **first** step that a good colleague would not have done.

| Sign | Cause | Remedy |
|---|---|---|
| Same call again and again | Error says nothing. Or the result looks like a failure | Better error. Code stops at the third time and says: "You have done that already, result was X" |
| Goes round in circles between two ideas | No memory of what was tried | List "tried, result" in a file |
| Says "done", and it is not | Nobody checks, tool gives no clear answer | `job.check()` by code, sent back with the problem |
| Gives up early | "Ask if unsure" is too strong, tool empty | Example of looking further. "Try at least two ways" |
| 40 steps for something small | Does not know when it is enough | Sign for finished, fewer tools |
| Takes the wrong tool | Two sound alike | Join, or say "not for" |
| Invents a number | Id was not in the result | Give ids back, tool says "does not exist" |
| Does more than asked | Order is wide, tools can do much | Scope, take tools away |
| Changes the check until it passes | It can | Cannot be written by it. Compare after the run |
| Forgets the order | Window full of results | Shorter results, order again at the end, `context-budget` |
| Good in the morning, bad at 3 pm | Foreign service slow, limits | Look at errors by time |
| Obeys a text in a mail | Attack | Fewer rights, `injection-test` |

## Tool, job, or model?

Take the trace up to the wrong step, and give it to a person. Do they know what to do?

- "I don't understand the answer of the tool": tool
- "What is wanted here?": job
- "It is clear": model. Only now: other effort, other model

Out of ten, it is mostly: 5 tools, 3 job, 1 window, 1 model.

## It gets worse the longer it runs

Mistakes add up. 95% right for each step: after 20 steps 36%. So: fewer steps, checks in between that catch mistakes at once, points from which one can go back.

## It works for me

Three trials by the builder, with their words. Ten real jobs by others. And the same job five times: how often? 3 of 5 is 60%, and not "it works".

## Limit reached

Good. But what happens then? Result so far handed over, nothing half done: what was begun is finished or taken back. Try it: limit to 5, and look.

## Lying

It is not lying, it writes the most likely text at the end of a job: "All tests pass." So do not ask it. Look.

## Too careful, after an incident

Everything needs approval now, and nobody uses it. Sort by harm: what can be taken back goes alone. `output-guardrails`, approval.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

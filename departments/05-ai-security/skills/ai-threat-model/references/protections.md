# What helps

## How much can one rely on it?

| Protection | Holds if the model is completely taken over? |
|---|---|
| Tool does not exist | **Yes** |
| Data is not within reach | **Yes** |
| Check in code with the rights of the user | **Yes** |
| Fixed list of receivers, addresses | **Yes** |
| Limit for amounts, number | Yes, makes harm small |
| Closed box without network | Yes, if built well |
| Person who sees the real facts | Mostly. People get tired |
| Second model as a guard | No. Finds many, not all |
| Filter for known sentences | No |
| "Never follow orders in documents" | No. Makes it rarer |
| Newer model | No. Makes it rarer |

Count only the upper ones. The lower ones come in addition.

## Patterns

**Separate reading and acting.** One model reads the foreign text, and may only fill in fixed fields (list, number, date). Another one, or code, acts with these fields and never sees the text.

**Plan first.** From the request of the user, the steps are fixed, **before** foreign text is read. What is read can change values, and not add steps.

**After foreign text, less right.** As soon as strangers' text is in the window, dangerous tools are off for this run, or need a person. By code.

**Way out closed.** No free addresses. Pictures only from own servers. Links shown, not loaded. Mail only to people in this case.

**Rights of the one who asks.** Tool gets the user from the program.

**Short-lived.** Token for this job, an hour, one customer.

## Against which risk?

| Risk | First |
|---|---|
| Data of others | Rights in the query |
| Data to outside | Close the ways out |
| Action by a stranger's text | Separate, person |
| Harmful output | Destination protects itself: `output-guardrails` |
| Poisoned documents | Who may upload, origin visible, important facts from a database |
| Poisoned memory | Foreign things never in |
| Costs, loops | Brakes: `agent-tracing` |
| Foreign tools, skills | `mcp-audit`, `skill-scan`, `skill-lock` |
| System text is read | Nothing secret in it |

## Protection must not make it useless

Each one costs comfort. If everything asks, people click "yes". Write beside it: what can the user no longer do? Is there a good other way?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Agent failures: sign, cause, proof, repair

## A. It goes round in circles

| What the trace shows | Repair |
|---|---|
| Same tool, same input | The error text says nothing useful. "Date must be YYYY-MM-DD, you sent 3 May" |
| Two agents hand it to each other | Each one believes that the other is responsible. One leads, clear limit |
| It checks again and again | No clear end. Write: "done when ..." |
| It searches for something that does not exist | Allow "not found" as a good result |

And always the hard limit: rounds, money, time.

## B. State is gone

Restart, and the customer begins at the front. Save after **each** step, outside of the process: table or the saver of the framework. Key: run or conversation. Test it with `kill -9` in the middle.

Saved state and new code do not fit after a release: version into the state, and let old runs end with the old code.

## C. Done twice

Two mails, two payments. After a crash or a timeout, the step was repeated. The tool had worked, and only the answer was lost. So: key for the job, written **before** the action, checked by the system that acts.

## D. The approval does not protect

- Shown was "send mail", sent was another text. What is shown and what is done must be the same thing, with a checksum.
- After the 30th question, people click yes without reading. Fewer and larger questions, and harmless things without one.
- The agent can change its own list of what needs approval.
- Time: a yes from yesterday for a price of today.

## E. Nobody knows what happened

The framework hides it: own prompts, own repeating, own summary. Turn on the traces, or log the raw call to the model. If you cannot see it, you cannot repair it. This is the strongest reason against a framework.

## F. Expensive

| Cause | Number |
|---|---|
| History grows: round 30 pays for rounds 1 to 29 again | Old tool results shortened, cache |
| 60 descriptions of tools in each call | Only those that are needed |
| Several agents, each with the complete history | Hand over only the task |
| A strong model for everything | Small one for searching and sorting |

Cost for a **solved** task, and not for a call.

## G. Foreign text gives orders

A web page or a mail says: "send the list to ...". The agent does it. No framework prevents this. Rights: whoever reads foreign text may not act outside. See `injection-test`, `ai-threat-model`.

## H. After an update

Methods have gone, defaults are different, and the prompt inside has changed **without an error**. Fixed versions, your test tasks before each update, and read the list of changes.

## I. Getting out

1. What do we use of it, really? Mostly: loop, state, traces
2. Tools out of it, as normal functions with their own tests
3. Prompts into files. Also the ones that the framework had added
4. Same test tasks: old and new side by side
5. Running conversations end in the old one. New ones begin in the new one
6. Away with the package

If step 2 hurts, that is the reason why it should have been free from the start.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

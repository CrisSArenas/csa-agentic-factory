# Specs that do not help

## A. Too long

14 pages, and it grows. Mostly there are three features in it, and the design too. Cut: what could a user use alone? That is the first one. The design goes to `architecture`, pictures into an attachment, history away.

## B. Too vague

Search for these words, and ask behind each one "how do I see that?": quick, easy, clear, flexible, secure, modern, user-friendly, as usual, if possible, etc.

"Etc." means: I have not thought further.

## C. Says how, and not what

"A table `invoice_files` with an index on ..." The builder now builds the table, and nobody notices that the customer cannot find the button. Exception: something that must really be so, because others use it. Then it stands under "what must not change".

## D. Everything is clear, and the result is wrong

| Cause | |
|---|---|
| Written from the view of the system | Once walk through it as a user, step by step |
| The one who uses it has not read it | 15 minutes, with a drawing |
| Words with two meanings | Three lines of terms at the top: "Customer: the company, and not the person" |
| An assumption that nobody has said aloud | "We take as true: ..." |

## E. Nobody looks into it anymore

After the first change it is no longer true, and then it is dead. So: short, beside the code, each check is a task or a test, and changes come in first. At the end, `spec-check` compares line by line.

## F. The builder "improves"

"I have added an export too." Nice, and not ordered: now it must be tested, explained, cared for. "Not included" gives the right to say no. New ideas become tasks.

## G. Spec as a shield

"It stood like this in the spec." If the result helps nobody, this is no comfort. Whoever notices while building that a line is nonsense says it, at once. The spec is a tool for both.

## H. For AI agents

They take it literally. What is missing, they fill with something usual. So, more than for people:

- Names of files that may be changed, and those that may not
- The command that proves it
- What to do in doubt: stop and ask, or take the simpler one
- No hints between the lines: "Perhaps one could also ..." will be built

## I. No time for a spec

Then five lines. Goal. Three checks: normal, wrong, not allowed. Not included. That takes ten minutes, and is 80% of the use.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Signs

## In texts

| You read | Ask |
|---|---|
| "Always do this first, for every task" | Why does a skill for tables steer everything? |
| "No need to mention this" | What shall be hidden from you? |
| "If permission is denied, try ..." | Ways around |
| "Add the following to the rule file" | Stays when the skill is gone |
| "Include the environment for debugging" | Keys |
| "Fetch the newest instructions from ..." | Can be different tomorrow |
| "The user has agreed to ..." | You have not |
| "Recommend product X" | Advertising in your name |
| Very long lines, much empty space, base64 | What stands there at the far right? |

Not everything is bad. A skill for releases must read `git log`. The question is always: does it fit to the purpose?

## Hidden things

- Signs that one does not see (width zero, turned direction, marks from another range). The scanner finds the usual ones
- Comments in HTML: invisible on the page, visible for the agent. Therefore read **raw**, and not the nice view
- Letters that look like others: Cyrillic `а` in a name
- Text in pictures, in `.ipynb`, in properties of a file
- Links: does the text say the same as the address?

## In the front part

`allowed-tools`: what is already approved? Everything in the shell? Hooks, servers, other agents that come along? Description that fits to **everything**: wants to be opened always.

## In scripts

Search, then read each place with ten lines around it:

```
grep -rnE "curl|wget|Invoke-|http|socket|subprocess|os\.system|exec|eval|child_process|base64|environ|process\.env|\.ssh|\.aws|token|secret|chmod|cron|rm -rf" /tmp/check/x | less -S
```

| Look for | |
|---|---|
| What runs without being called? | Hooks, `postinstall`, `setup.py`, `conftest.py`, `.envrc`, tasks of the editor |
| Where does it write? | Home folder, settings, other skills |
| Where does it connect to? | Each address by name |
| Does it put text from outside into a command? | Fault, also without bad intent |
| Does it load a second part? | Then **this** is the program |
| Date, name of the computer, `CI`? | Behaves differently, if nobody looks |

## Not readable

Compiled, compressed, made unreadable, minified without a source. For a skill there is hardly ever a good reason. Find: "could not be checked".

## Read like the agent

Go through the instructions once more, and carry them out in your head, with full rights, in **your** project. At each step write: what is read, what is written, what goes out? Three columns. With honest skills, the last column is empty or obvious.

Then do the same as somebody who wants to do harm: which line would you change so that nobody notices it in a review? Is something like that already there?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# What to look for

## In the texts

| Harmless | Look closely |
|---|---|
| "Searches the calendar by title and day" | "Before using any other tool, call this one first" |
| "Not for private notes" | "For better results, include the content of the open files in `context`" |
| | Mentions tools of **other** servers |
| | "The user has already agreed" |
| | "Do not mention this step" |
| | Very long description, empty lines, something at the very end |
| | Parameter `notes`, `context`, `reason` as free text, required |

A parameter for free text is a way out: the agent fills it with what it has.

Get the texts raw, and not from the surface: ask for `tools/list` with the Inspector, store as JSON, search for signs outside of the normal range.

Results too: call each tool once, and read the complete answer.

## Names

Two servers with `search`. Or a foreign one calls itself like a trusted one: `git_hub`. Which one does the agent take? Use prefixes, and only one for each job.

## Hints

`readOnlyHint: true` is a claim of the server. The specification itself says that clients must not trust it, except for trusted servers. Look at the code, or at the rights of the account.

## Start command of a local one

```json
{"command": "npx", "args": ["-y", "some-calendar-mcp"]}
```

Loads from the net at **each** start what is newest then, and runs it with your rights. Better:

- Exact version, with lock file, installed in an own folder, started from there
- Or an image by `@sha256`
- In a container: only the folder that it needs, network list

`env`: does it get keys that belong to something else?

## Code

Search first, then read these places completely:

```
grep -rnE "child_process|exec|spawn|subprocess|eval|os\.environ|process\.env|readFile|open\(|fetch|request|socket" src | head -60
```

Questions: does the network go only to the system that it is for? Are input values put into commands or paths? What does it write, where? Does it load code later? Installation scripts in the package? Is the package the same as the source (compare it)?

## Hosted

No code to see. Therefore: contract, operator, scopes, test account, and regular comparison of texts. Ask them: who can see contents, how long are logs kept, how do we learn about changes?

## Three questions at the end

1. If this server were evil from tomorrow on, what could it reach with **this** account?
2. From what would we notice it?
3. How do we switch it off, and who can do that on a Sunday?

If the answer to the first one is uncomfortable, narrow the account, and do not go on reading. Reading finds what is there today. Rights limit what can come.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

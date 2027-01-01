# Writing docs that stay right

## Four kinds of pages

Each page has one purpose. If it has two, divide it. The idea comes from [Diátaxis](https://diataxis.fr/).

| Kind | Reader says | Form |
|---|---|---|
| First steps | "I am new, take my hand" | One way, no choices, success at the end |
| Instruction | "I want to do X" | Steps for exactly this |
| Looking up | "What was the name of it?" | Table, complete, same order |
| Explanation | "Why is it like that?" | Text, reasons, limits |

*Checked on 2027-01-01.*

Most of the time, explanations stand in the middle of instructions. Take them out, and put a link there.

## Short rules

1. The result first: "This creates an order." Then how.
2. One step, one action. Then what you see if it has worked.
3. Say "you", use the present, short sentences.
4. The name in the docs is exactly the name on the screen.
5. What can go wrong stands at the step where it goes wrong.
6. Warning **before** the dangerous step, and not after it.
7. No "simply", "just", "obviously". If it were simple, nobody would read it.
8. Numbers with a unit and a limit: "up to 20 MB".

## Before and after

| Weak | Better |
|---|---|
| "The system offers various possibilities for configuration." | "You change settings in `config.yml`." |
| "From version 4 on, it is now also possible to..." | "You can export as CSV." |
| "Run the script." | "Run `python load.py`. It prints `42 rows loaded`." |
| "Click here" | "See: Restore a backup" (the words are the link) |
| "If there are problems, contact us." | "`port in use`: stop the other program, or set `PORT=3001`." |

## The README

In this order, on one screen page:

1. What is it, for whom? Two sentences.
2. How does it look? One picture or one output.
3. First success: three to five commands.
4. Where next? Links to instructions, looking up, help.
5. State, license, contact.

## Docs for agents

`AGENTS.md` is carried out, and not only read. So:

- Commands that are right, in the exact form
- Rules with a border: "Do not change `db/old/`", and not "be careful with the database"
- Short. Each line is read for each task, and costs something
- No wishes which nobody checks. Better a command in `quality-bar`
- Nothing secret

After each change: let a fresh agent do a usual task.

## Pictures

Only if words are not enough. Show a part, and not the whole window. Invented data. A description for people who cannot see it. And a list in which each picture has its page, or nobody finds them after a redesign.

## Language

Is the reader not a native speaker? Use common words, always the same word for the same thing, no jokes that need a culture. Technical words are explained at the first place, or linked.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

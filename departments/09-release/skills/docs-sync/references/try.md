# Trying the docs

## A clean place

Your computer knows too much: installed tools, sign-ins, settings from last year. Use instead:

- an empty container with the system that your readers have,
- a fresh user account on the computer,
- or at least a fresh copy in an empty folder, without your settings.

```
docker run --rm -it -v "$PWD:/src:ro" ubuntu:24.04 bash
```

Read-only (`:ro`), so that nothing happens to your project. Copy it inside before you start. Downloading the image needs the yes of the owner of the computer.

## The course

1. Start at the place where a new person begins, usually the `README`.
2. Do only what stands there. Copy commands, do not type them from memory.
3. Compare the output with the one that is promised.
4. Write down each moment in which you hesitate. Hesitating is a finding too.
5. Measure the time until the first success.

| # | Line in the docs | Expected | Happened | Kind |
|---|---|---|---|---|
| 1 | `npm start` | Page on port 3000 | `DATABASE_URL missing` | missing |
| 2 | "Click on Settings" | | Is now called "Account" | wrong |

## Checking names

```
python scripts/check_docs.py docs README.md --gone "--old-flag" --gone "OLD_SETTING"
```

The other direction is as important: what exists and is **not** described?

```bash
# settings that the code reads, compared with the docs
grep -rhoE 'process\.env\.[A-Z_]+' src | sed 's/.*env\.//' | sort -u > used.txt
grep -rhoE '\b[A-Z]+(_[A-Z]+)+\b' docs README.md | sort -u > described.txt
comm -23 used.txt described.txt
```

What appears is read by the code and described nowhere. Not everything needs to be: internal things stay internal.

## Examples that check themselves

| Kind | Way |
|---|---|
| Commands | A script in CI runs the quick start, each night |
| Code | Examples are real files with tests, and the page includes them |
| Python | `python -m doctest page.md` checks lines with `>>>` |
| Answers of an interface | Created from the description, or compared with a real answer |
| List of commands | Output of `--help`, created automatically |

Start with a single one: the quick start. It is read the most, and breaks first.

## Trying with an agent

Give a fresh agent only the docs and a task: "Set it up and create the first order." No further help. Where it guesses or invents, something is missing. This is no replacement for people, but it finds holes in ten minutes. Read everything it wants to run first, and use the closed place.

## Writing down the result

At the top of the page or in a list: "Tried on 2027-01-12 with version 5.2, Ubuntu 24.04, 6 minutes." This tells readers how much they can trust it, and tells you what is due again.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

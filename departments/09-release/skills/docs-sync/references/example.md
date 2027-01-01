# Example: a quick start with five holes

*Made up, to show the way. The program and the numbers are invented.*

## The reason

A tool for booking rooms, used by other companies. The support says: "Each second installation writes to us." Version 5 has been out for three weeks. The docs say: "Ready in 5 minutes."

## What has changed?

`git diff --stat v4.9..v5.0`, and read through the changed files:

| Name | State |
|---|---|
| `roomctl init` | is now called `roomctl setup` |
| `ROOM_DB` | is now called `DATABASE_URL` |
| `--demo` | new: fills in sample data |
| Port 8000 | now 8080 |
| Export as XML | gone |

## Searching

```
$ python check_docs.py docs README.md --gone "roomctl init" --gone "ROOM_DB" --gone "XML"
README.md:31  old word: roomctl init
docs/install.md:12  old word: roomctl init
docs/install.md:19  old word: ROOM_DB
docs/export.md:3  old word: XML
docs/export.md:40  missing file: xml-format.md
14 files, 5 problems
```

Also in an error message of the program: "Please run `roomctl init`". The program itself sent people the wrong way.

## Trying it

Empty container, only the README:

| # | Happened | Kind |
|---|---|---|
| 1 | `roomctl init`: unknown command | wrong |
| 2 | Python 3.11 is needed, stands nowhere. The container had 3.10 | missing |
| 3 | `DATABASE_URL missing` | wrong name |
| 4 | Started. Page on 8000 does not answer | wrong |
| 5 | Empty page. What now? | missing |

With knowledge from the code: 26 minutes instead of 5. Somebody without it would have given up at number 1.

## The repair

```markdown
## Start

You need Python 3.11 or newer.

    pip install roomctl
    roomctl setup --demo

Open http://localhost:8080. You see three sample rooms.

`port in use`? Run `PORT=8081 roomctl setup --demo`.
```

The long list of settings moved to its own page, and is now created from the code. `export.md` became half as long, and the XML part is gone. The old address leads to the new page.

The error message was changed, and a small addition made the largest difference: `roomctl init` still exists, and says "This is now called `roomctl setup`."

## Somebody who does not know it

A colleague from accounting, docs only, the writer is silent beside her. 7 minutes. She hesitated once: "What is localhost?" One half sentence added.

## Keeping it

- CI runs exactly the four lines from the README in an empty container each night, and asks for the page on 8080
- `check_docs.py` for each change
- In the template for pull requests: "Docs: changed / not needed, because ..."

After two weeks, the night run was red: a package needed a system library. Found before the first customer.

## The numbers

| | Before | After four weeks |
|---|---|---|
| Time to the first success | 26 minutes, with help | 7 minutes, without |
| Mails about the installation, each week | 22 | 5 |
| Lines in `README` and `install.md` | 340 | 120 |

## What can be learned

- Reading had not found holes 2 and 5. Only trying did.
- Less than half of the text, and about three quarters fewer questions: 22 - 5 = 17 of 22.
- The best place for the help was the error message.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

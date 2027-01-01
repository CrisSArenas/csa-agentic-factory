# Where are the tokens?

## First step

Send only "hello", and look at the number for the input. That is what is paid before any work.

| Part | How to count |
|---|---|
| Instructions, rule files | Count text with the counter of the provider |
| Tools | With and without: difference |
| Skills | Name + description of **all** installed ones |
| Memory, index | Text |

Programs for coding show it themselves (`/context` in Claude Code).

Rough: one token is 3 to 4 letters in English, fewer in other languages and in code. For decisions count, do not estimate.

## Over a run

```
step   instr  tools  history  results   sum
1       3.1    9.8     0.2      0      13.1k
10      3.1    9.8     4.0     31.5    48.4k
30      3.1    9.8    11.9    118.0   142.8k
```

Almost always: results. Then which ones?

```
largest results in run r_88
  read_file  big_module.ts         21.4k   used: 40 lines
  test run                         18.9k   used: 3 errors
  search "user"                    11.0k   used: 2 hits
```

"Used" read by hand in a run or two. It tells at once what to do.

## How much is too much?

No number for all. Find your own: the same cases, with the needed information and more and more other text around it. Where does it fall?

Signs from practice: rules from the top are no longer kept, it reads files again that it has already read, it takes names from an old file.

## Budget

Write it down, as for money:

| | At most |
|---|---|
| Fixed part | 8k |
| Single result | 5k, otherwise into a file |
| Window in work | 60%, then notes and new |
| Skill descriptions | 2k together |

## Check in the pipeline

```python
import json, pathlib, sys
limit = 24_000                       # letters, about 8k tokens
parts = {p: len(pathlib.Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:]}
print(json.dumps(parts, indent=1), "sum", sum(parts.values()))
sys.exit(sum(parts.values()) > limit)
```

`python check_size.py AGENTS.md CLAUDE.md`. Red if somebody adds something without taking something away.

## Cost

With cache, the fixed part costs little, and it still takes attention. So do not say: "It is cached, so it does not matter."

## Read one run by hand

Numbers tell how much, and only reading tells what for. Take a middle run, and mark each result with one of these:

| Mark | Means | Then |
|---|---|---|
| Needed | The next step would have been wrong without it | Keep |
| Partly | Three lines of 400 | Shorten the tool, or search first |
| Twice | Was there already | Notes, or read only what has changed |
| For nothing | Nobody used it | Why was it asked for? |

Twenty minutes. Mostly more than half is "partly" or "for nothing".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

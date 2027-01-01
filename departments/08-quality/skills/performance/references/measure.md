# Honest numbers

## Rules

1. **The same each time.** Same data, same machine, same settings, nothing else running.
2. **Real sizes.** Copy the numbers of rows and the lengths of texts from production, with invented contents.
3. **First run apart.** Starting, caches and connections make the first one slow. Both are interesting: cold and warm.
4. **Several runs.** At least ten for short things. Write down the middle value and the range.
5. **From the place of the user.** Ten milliseconds on the server are of no use if the page needs six seconds.

## Middle, average, 95 percent

Ten times in milliseconds: 90, 95, 98, 100, 100, 102, 105, 110, 120, 2,080.

| | Value | Says |
|---|---|---|
| Average | 300 | Nobody has experienced this time |
| Middle value | 101 | The usual case |
| Largest | 2,080 | One of ten waits two seconds |

For users use the value below which 95 or 99 of 100 requests lie (p95, p99). A page that makes 20 calls is nearly always as slow as the slowest of them.

## Commands

| Area | Command or tool |
|---|---|
| A command | `python scripts/bench.py --runs 10 -- python job.py` |
| Old against new | `python scripts/bench.py --before "python old.py" --after "python new.py"` |
| One address | `curl -s -o /dev/null -w "%{time_starttransfer} %{time_total}\n" https://test.example.com/` |
| Python | `python -m cProfile -s cumtime job.py` |
| Node | `node --cpu-prof app.js`, then open the file in the browser tools |
| Go | `go test -bench . -benchmem`, `go tool pprof` |
| Postgres | `EXPLAIN (ANALYZE, BUFFERS)`. Attention: it really runs the statement |
| Page | Performance view of the browser, with a slow processor and slow network switched on |
| Many users | A load tool against a **test system**, slowly increasing |

`bench.py` says "not clear" when the ranges overlap. That is no mistake of the tool. Then take more runs, or the change does not matter.

## Web pages

Google's Core Web Vitals are a useful goal. They count as good if 75 of 100 visits reach these values:

| Name | Meaning | Good |
|---|---|---|
| LCP | The largest thing is visible | 2.5 seconds or less |
| INP | Answer to a click or key | 200 milliseconds or less |
| CLS | Jumping around of the page | 0.1 or less |

*Checked on 2027-01-01: [web.dev/articles/vitals](https://web.dev/articles/vitals).*

A test in the laboratory shows if a change helps. Only real visits show if the users have a problem. Use both.

## The table of parts

Write where the time goes, until the sum is right:

| Part | ms | Share |
|---|---|---|
| Wait for the server | 300 | 30 % |
| Load script | 450 | 45 % |
| Draw | 200 | 20 % |
| Unknown | 50 | 5 % |
| **Sum** | **1,000** | **100 %** |

Up to 10 percent unknown is fine. More means: look further, before you change anything.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Ways of searching

## The table

Write it down, also if it seems too much. After an hour, one no longer knows what was already tried.

| Possible cause | If true, I would see | If not | Cost | Result |
|---|---|---|---|---|
| Cache gives old data | Right after clearing it | Still wrong | 1 min | No, still wrong |
| Time zone | Only between 22 and 24 o'clock | At all times | 2 min, query | **Yes**, all 31 |
| Two at the same time | Pairs within milliseconds | Alone | 5 min | |

Cheapest first, and not the one that you like most.

## Halving

| Where | How |
|---|---|
| In time | `git bisect`, versions of the program, backups of the data |
| On the way | Look in the middle: is the value still right there? Then the fault is behind |
| In the data | Half of the lines |
| In the settings | From working to not working, one after the other |
| In the system | Call the part directly, without everything in front of it |

## Compare

Something similar **works**. What is the difference? Another customer, another computer, yesterday, another browser. Put both side by side: settings, versions, requests, headers. The difference contains the cause.

## Look inside

- **Debugger** for one place and one run. Stop under a condition: `if order_id == 417`
- **Output** for things over time. With a mark (`DBG42`), so that you find them all again and take them out
- **Trace** over several services: `distributed-tracing`
- **Profiler** for slow
- **Recording** of the network, for "he says, she says"

## Only sometimes

1. Count: how often in 100?
2. What do the bad ones have in common? Table with time, customer, machine, size, version
3. Make it more frequent: more load, slower network, fewer threads, random order, other clock
4. Two at once? Put a pause at the dangerous place. If it then **always** happens, that is it

## Only in production

Differences: amount of data, real names (`O'Brien`, `ß`, empty), age of the data, load, rights, clock, several copies, something in front (proxy, CDN). Ask production by reading: logs, numbers, queries. More output behind a switch, for one customer. Copy of the data, without names.

## Stuck

- Is it really this file, this version, this server? Put a wrong line in: does it break?
- Saved, built, restarted, cache?
- Explain it aloud, line by line
- What did you **not** look at, because "it surely is right"?
- Sleep, or a fresh agent. Give it the fault and the command, and not your opinion

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

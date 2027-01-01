# Tools by language

Reading and stopping in your copy is free. In production only with a yes: some of these stop the program for a moment.

| | Stop and look | Where does a running one stand? | Slow |
|---|---|---|---|
| Python | `breakpoint()`, `python -m pdb` | `py-spy dump --pid N` | `py-spy record`, `cProfile` |
| Node | `node --inspect-brk`, `debugger;` | `kill -USR1 N`, then inspector | `--cpu-prof` |
| Java, Kotlin | Debugger of the IDE, `jdwp` | `jcmd N Thread.print` | Flight Recorder |
| .NET | Debugger of the IDE | `dotnet-stack report -p N` | `dotnet-trace` |
| Go | `dlv debug`, `dlv test` | `pprof/goroutine?debug=1` | `pprof` |
| Rust, C | `rust-gdb`, `lldb`, `rr` (records and plays backwards) | `gdb -p N -batch -ex "thread apply all bt"` | `samply`, `perf` |
| Browser | Breakpoints, also "on change of this element" and "on this request" | | Performance |
| SQL | `EXPLAIN ANALYZE` | `pg_stat_activity` and equal | |
| Shell | `bash -x`, `set -euo pipefail`, `shellcheck` | `ps`, `strace -p N` | `time` |

## Git

```
git bisect start BAD GOOD && git bisect run ./show-fault.sh
git log -S "discount * " -- src/          when did this text come or go?
git log -L 40,60:src/report.ts            history of these lines
git blame -w -C src/report.ts             who and when, without spaces, also when moved
git stash; ./show-fault.sh; git stash pop is it my change at all?
```

## Ask a service directly

```
curl -sv https://api.example.com/orders/417 2>&1 | grep -E '^(<|>)|time'
curl -s -o /dev/null -w '%{http_code} dns %{time_namelookup} connect %{time_connect} first %{time_starttransfer} total %{time_total}\n' URL
```

The same with the headers of the browser ("Copy as cURL"), and then leave away one after the other.

## Good output

Not `here`, `here2`. But: where, which thing, which value, of which kind.

```
DBG42 applyDiscount order=417 price=1305 (number) discount="15" (string)
```

The kind in brackets has just solved the fault.

## Before you take a tool

Is it a question about one place and one moment (stop), about the order in time (output), or about the place of the time (profiler)? Taking the wrong one costs an hour. And the message that stands there already is the quickest tool of all.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

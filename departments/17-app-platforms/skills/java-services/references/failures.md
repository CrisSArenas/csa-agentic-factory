# Java failures: sign, cause, proof, repair

## A. Spring and JPA

| Message or sign | Cause | Repair |
|---|---|---|
| `LazyInitializationException` | The transaction is over, and now somebody wants the list | Load it in the service (`JOIN FETCH`, projection). Not `EAGER`, not open-in-view |
| `@Transactional` has no effect | Called from the same class, `private`, or exception was caught inside | Other class. Or `TransactionTemplate` |
| It did not go back, although an exception came | Checked exception | `rollbackFor = Exception.class` |
| `UnexpectedRollbackException` | Inside something failed, was caught, and the outer one wants to write | Let it go through, or `REQUIRES_NEW` on purpose |
| 300 questions for one page | N+1 | See above. Test with a counter |
| `OptimisticLockException` | Two changed the same | Right! Tell the user, or try again with new data |
| `detached entity passed to persist` | It has an id already | `merge`, or load and change |
| `HikariPool-1 - Connection is not available, request timed out after 30000ms` | All connections are used. Long transactions, foreign calls inside, leaks | `leak-detection-threshold=20000` in test shows where |
| `No qualifying bean` | Package is not scanned, condition not fulfilled | Start with `--debug` |
| 401, 403 for no reason | Spring Security: order of the rules, CSRF | `logging.level.org.springframework.security=TRACE` in test |

## B. It hangs

```
jcmd PID Thread.print > t1.txt      three times, 10 seconds apart
jcmd PID Thread.dump_to_file -format=json t.json      with virtual threads
```

What stands three times at the same place? `BLOCKED` at a lock: who holds it? `socketRead`: waits for somebody, without an end. All `http-nio` threads in `getConnection`: pool.

## C. Memory

| Message | |
|---|---|
| `Java heap space` | Leak or too small? After each full collection: does the lowest point rise? Then leak |
| `GC overhead limit exceeded` | The same, slowly |
| `Metaspace` | Classes are made again and again: proxies, scripts, redeploy |
| Killed by the container (137), **without** a Java message | Memory outside of the heap: threads, buffers, libraries. `-XX:NativeMemoryTracking=summary`, `jcmd PID VM.native_memory`. Heap at 70%, not at 90% |

Picture of the memory: `jcmd PID GC.heap_dump`, only with a yes, stored safely, deleted afterwards. Open with Eclipse MAT: "Leak Suspects". Mostly: `static Map`, `ThreadLocal`, cache without an end, a list with 2 million entities in one session.

## D. Slow

Java Flight Recorder may run always (about 1%):

```
jcmd PID JFR.start duration=60s filename=/tmp/a.jfr settings=profile
```

Open with JDK Mission Control: processor, waiting, locks, allocation, pauses. First look: does it calculate or does it wait?

- Each minute a pause: GC log. Much garbage by large lists, JSON of 50 MB.
- The first minute is slow: not warm yet. Warm up before visitors come.
- `synchronized` around something with the network.
- Logging with text put together, in a loop.

## E. Virtual threads

- Until Java 23: `synchronized` with waiting inside holds the real thread. `-Djdk.tracePinnedThreads=full`. Java 24 and newer: almost gone.
- Everything gets slower after switching on: now 5,000 at once want the 10 connections, or the foreign service. Limit.
- `ThreadLocal` with large things: now thousands of times.

## F. Dates, numbers, text

`LocalDateTime` for a moment: wrong, use `Instant` or `OffsetDateTime`. `new BigDecimal(0.1)`: from text. `equals` with `BigDecimal`: `2.0` is not `2.00`. `HashMap` with a key that is changed afterwards. `String.format` with the language of the server.

## G. After an upgrade

`ClassNotFoundException: javax...`: now `jakarta`. `NoSuchMethodError`: two versions of a library, `mvn dependency:tree -Dverbose`. JSON looks different: new Jackson. Settings are ignored: renamed, `spring-boot-properties-migrator` tells it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

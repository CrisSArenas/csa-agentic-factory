# Limiting the damage

| Way | Good if | Before it, check |
|---|---|---|
| Previous version | It began with a release | Can the old version read the new data? |
| Switch off | The new function has a switch | What do users see then? |
| Previous setting | A setting was changed | Is there a saved old value? |
| Leave out a part | A side thing pulls the main thing down | Recommendations away, checkout stays |
| Only reading | Data is being damaged | Say it on the page |
| Less load | Overloaded | Who may wait? Jobs before customers |
| More resources | Real growth | Does it reach the next limit, such as the database? |
| Restart | Memory full, hanging connection | **First** save logs and state |
| Turn to another place | One zone or provider is down | Is the data there up to date? |
| Stop everything | Something wrong is being sent, paid or deleted | Owner. Better nothing than wrong |

## The order of thinking

1. Is the harm growing each minute? Then stop first, even if the step is rough.
2. Is there a change that fits the time? Take it back, without proof. If it was not the cause, you have lost a few minutes and can bring it back.
3. No change? Look where the sign begins: which part is the first one with errors?

## One thing at a time

```
10:31  Step: version back to 5.1.3.   Expect: errors below 1 % within 5 min.   Who: Jo
10:37  Errors 0.4 %.   Worked.
```

Two steps at once save a minute, and afterwards nobody knows what helped. If a step has no effect, take it back, or at the end you have six strange states.

## Save first, then touch

Two minutes that are worth it:

- Logs of the last hour into a safe place
- List of processes, connections, queues, free space
- Number of the version and the settings (names, no values)
- For databases: which statements are running, who blocks whom?
- A picture of the curves

If an attack is possible: do not switch off and do not clean up, before `security-incident` has looked at it.

## Dangerous shortcuts

| Tempting | What happens |
|---|---|
| Delete the logs because the disk is full | The traces are gone. Better compress, move, enlarge |
| Empty the queue | These were orders |
| Kill all connections | Everybody comes back at the same time |
| Empty the cache | The database gets everything at once |
| Restore the backup | All since then is gone. Only when nothing else works, and first into a copy |
| Switch off checks or rights | Stays like this for months |
| Quickly change a row in production | Without a filter it was all rows. First `SELECT`, in a transaction, two people |

## After coming back

Load does not return slowly. All jobs, clients and people come at once. Let them in step by step: first a part of the traffic, then the jobs. Watch the next weak point, usually the database.

## Temporary things

Write each one into a list, with its owner and an end: switch off, larger machine, special right, alarm muted. The incident is closed only when the list is empty.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

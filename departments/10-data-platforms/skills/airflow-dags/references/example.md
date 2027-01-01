# Example: tasks stuck in queued every night

*The company and the numbers are made up. The method and the arithmetic are real.*

## 1. The problem in one line

> Since last week, 8 to 12 tasks fail every night between 2:10 and 3:00. They have no logs. The morning report is late.

The setup: Airflow 3.4, one scheduler, Celery, 2 workers with 16 slots each. So 32 tasks can really run.

The team has a proposal: "Raise `task_queued_timeout` to one hour, and add a third worker."

## 2. Which state?

The failed tasks went `queued`, back to `scheduled`, `queued` again, then `failed`. They never were `running`. That explains the missing logs: no code ever started. So we look for the workers, not at the code.

| Possible cause | If true, I would see | Found |
|---|---|---|
| Workers die at night | Gaps in the heartbeat, OOM in the machine logs | **No.** Both workers are healthy, memory at 40% |
| Wrong queue | The same tasks never run | No, they run at noon |
| All slots are busy | 32 running tasks at 2:10 | **Yes** |

The first line was the first idea of the person on duty, because "no logs" sounds like a crash. The machine logs ended it.

## 3. Who holds the slots?

At 2:10, sorted by operator:

| Running tasks | Count | Processor use |
|---|---|---|
| `S3KeySensor`, waiting for files from partners | 26 | close to zero |
| Real work | 6 | normal |
| Together | 32 | |

26 of 32 slots, 81%, wait for files that arrive between 2:30 and 2:50. Two weeks ago it was 11 sensors. Since then 15 partners were added, each with its own Dag.

Behind them, 41 work tasks want to start, each about 4 minutes long. 6 run, so 35 wait. With 6 free slots, about 15 tasks are done in 10 minutes. The rest reaches the limit of 600 seconds.

## 4. Why `queued` and not `scheduled`?

With `parallelism = 32`, the other tasks would have waited in `scheduled`, without any time limit. But it is set to **96**. In the history of the settings: changed from 32 to 96 nine days ago, "to go faster".

So 67 tasks (26 + 41) are all below 96, and all are handed over at once to workers that have 32 places. The change made nothing faster. It turned harmless waiting into failures.

**Cause in two sentences:** sensors hold 81% of the slots while they wait. A `parallelism` of three times the real slots lets the others time out.

## 5. The repair

| # | Change | Why | Way back |
|---|---|---|---|
| 1 | `deferrable=True` for the 26 sensors | They wait in the triggerer and hold no slot | Remove the word |
| 2 | `parallelism` back to 32 | Waiting belongs in `scheduled` | Set it to 96 |
| 3 | `timeout` of 3 hours for each sensor, and a message to the partner team | Nobody had set one, and the default is 7 days. So a missing file could hold a slot for a week | Remove it |

Not chosen: a third worker. It costs money each month, and 16 more partners would fill it with waiting too. Also not chosen: the longer timeout. The report would still be late, only without an error.

**Checked first:** a triggerer runs (`airflow jobs check --job-type TriggererJob`), and it can carry 1,000 waiting tasks. We have 26.

The owner said yes to changes 1 and 3 for five Dags on the first night, and for all on the second. Change 2 came last, on its own, so that we could see what each one did.

## 6. The proof

41 tasks on 32 slots: 32 start at once, and 9 wait for one round. Two rounds of 4 minutes are 8 minutes. That was the expectation. The measured nights:

| | Before | Change 1 and 3 | All three |
|---|---|---|---|
| Sensors that hold a slot at 2:10 | 26 | 0 | 0 |
| Longest time in `queued` | over 10 min | 4 min 20 s | 9 s |
| Failed without logs | 8 to 12 | 0 | 0 |
| The 41 tasks are done at | 3:10 | 2:09 | 2:09 |

Three nights without a failure, and the same number of files and rows as on the days before.

## 7. So that it does not come back

- `scripts/dag_lint.py` runs for each pull request. It reports sensors without `deferrable` or `mode`.
- An alert when a task is in `queued` for more than 5 minutes. That is half of the limit, so there is time to act.
- The setting `parallelism` has a comment: "Must fit the worker slots. Today 2 x 16."

## The report

> **Cause:** 26 waiting sensors held 26 of 32 slots, and `parallelism` of 96 pushed 67 tasks to workers with 32 places.
> **Repair:** the sensors wait without a slot, and the limit fits the workers again.
> **Result:** the 41 tasks end at 2:09 instead of 3:10. No extra machine.
> **Not checked:** what happens if the triggerer stops. Proposal: a second one.

## What to notice

- The state named the responsible part. Nobody had to read the code of the failed tasks.
- Two causes worked together. The sensors filled the slots, and the setting turned the waiting into failures.
- A bigger limit is not more capacity.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

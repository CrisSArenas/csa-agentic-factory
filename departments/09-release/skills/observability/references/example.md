# Example: a job that had been silent for nine days

*Made up, to show the way. The company and the numbers are invented.*

## What happened

Each night, a job sends reminders for appointments to patients. A practice calls: "More people than usual are not coming." Look: no reminder had been sent for nine days. No error, no alert, all servers green.

The cause was small: after a change, the query for tomorrow's appointments returned an empty list. The job said "0 reminders sent", and ended successfully.

## The questions

With the owner: what do you want to know at any time?

1. Did the patients get their reminder?
2. Can practices enter appointments?
3. If not, since when, and who is affected?

Until then there were: processor, memory, disk, number of errors.

## What was built

**Numbers for users**

| Number | Normal | Rings |
|---|---|---|
| Reminders sent / appointments tomorrow | 97 to 99 % | below 90 %, at 19:00, by phone |
| Last successful run | each day 18:30 | older than 25 hours |
| Entering an appointment successful | 99.7 % | below 98 % for 10 minutes |

The first line is the decisive one. It compares **two different sources**: what should be, and what was. The job alone cannot know that its empty list is wrong.

**Logs.** One line for each run, and one for each reminder:

```json
{"time":"2027-01-11T18:30:44.120Z","level":"info","service":"reminders","version":"3.8.1","run_id":"r_0111","action":"run_finished","result":"ok","appointments":1840,"sent":1806,"failed":34,"ms":41200}
```

1,806 + 34 = 1,840. The code checks this sum itself. If it is not right, the result is called `incomplete` and not `ok`.

No names, no telephone numbers, no kind of treatment. For an appointment at a doctor's, even the name of the practice says something about health. So only internal numbers. The person responsible for privacy agreed: 30 days.

**Alert**

```
[1] Reminders: only 0 % of 1,840 sent
First step:  look at the run: <link>. Query empty or sending refused?
Repeat:      job can be started again, does not send anything twice
Until:       20:30, after that no messages to patients
```

## The trial

Three failures were made in the test system:

| Made | Noticed after | Cause found after |
|---|---|---|
| Query returns nothing | 30 minutes (next check at 19:00) | 4 minutes |
| Provider refuses everything | 30 minutes | 2 minutes |
| Job does not start at all | **not at all** | |

The third one: the alert "older than 25 hours" calculated from a number that the job itself writes. In the test system there had never been a run, so there was no value, and "no value" did not ring. Changed: missing value rings too. Tried again: rings.

## After two months

- One real alert: the provider had changed a setting. Noticed 19:00, sent by 19:25. No patient noticed it
- 11 old alerts deleted (processor, memory), because nobody had ever done anything about them
- Cost for logs: less than before, because "debug" had been on for a year

## What can be learned

- A job that does nothing looks like a job that has nothing to do.
- Compare what should be with what is, from two sources.
- Without the trial, the most important alert would have been quiet in the most important case.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: 2.3%, and the app disappears

*Made up. The arithmetic is real.*

## 1. The mail

> "Your app exceeds the bad behavior threshold: user-perceived ANR rate 2.3%."

The limit is 0.47%. Since this week, 30% fewer installations: Play shows it less. An app for parcels, 340,000 people a day.

2.3% of 340,000 = 7,820 people with a frozen screen. **Each day.**

## 2. By what?

Play Console, ANRs of the last 28 days, grouped:

| Stands at | Share |
|---|---|
| `SharedPreferencesImpl.awaitLoadedLocked` in `Application.onCreate` | 58% |
| `QueuedWork.waitToFinish` | 21% |
| `SQLiteDatabase` in `ParcelReceiver.onReceive` | 12% |
| Rest | 9% |

By phone: 81% of them with 3 GB of memory or less. In the office, nobody has one like this.

## 3. The first two are the same thing

One file of `SharedPreferences`, used since 2016. Looked at on a real phone: **4.1 MB**. In it: the complete history of parcels as JSON, rewritten with each change.

At the start, the main thread waits until the file was read and taken apart. Old phone: 2.8 s, if the disk is quiet. In the morning, when everything starts, 7. Above 5: ANR.

`apply()` sounds harmless ("writes later"). But when leaving the screen, the system waits until it was written. That is the 21%.

## 4. Order

| Step | Takes away | Work |
|---|---|---|
| 1. History out of the file into Room | 58 + 21 = 79% | 3 days, with migration |
| 2. Receiver: WorkManager | 12% | Half a day |
| 3. The rest of the file into DataStore | Some | 2 days, later |

```kotlin
class ParcelReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val id = intent.getStringExtra("id") ?: return
        WorkManager.getInstance(context).enqueueUniqueWork(
            "parcel-$id", ExistingWorkPolicy.KEEP,
            OneTimeWorkRequestBuilder<ParcelWorker>().setInputData(workDataOf("id" to id)).build(),
        )
    }
}
```

## 5. The migration, and what nearly went wrong

On the first start, the 4 MB must be read **once more**. On the main thread: each old phone gets a last ANR. So in a worker, with a screen that says "preparing". If it is killed in the middle: begins again, because the old file is deleted only at the end.

Tested with 9 real files from volunteers (without names). One was broken in the middle, cut off. The old app had lived with that: it showed an empty history. The new one crashed. Now: what can be read is taken, the rest is reported.

## 6. Steps

| Day | Share | ANR of the new version |
|---|---|---|
| 1 | 1% | 0.31% |
| 3 | 5% | 0.28% |
| 5 | 20% | 0.29% |
| 8 | 100% | 0.27% |

2.3% -> 0.27%. Play counts 28 days: after four weeks, the warning was gone, and the installations came back in the fifth week.

Start on the old phone: 6.9 s -> 1.6 s. Nobody had asked for that. In the reviews: "finally quick".

## 7. What stays

- A phone with 3 GB, bought for 90, lies on the table. Each release is tested on it
- `StrictMode` in debug: reading from disk on the main thread is a crash
- Macrobenchmark in the pipeline: start above 2 s is red
- Alarm at 0.3%, and not first when Google writes

## What to notice

- 79% in one file. First group, then repair.
- The phones in the office could not show it.
- The repair itself had the same danger: reading the large file one more time.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

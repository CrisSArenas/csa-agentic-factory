# Example: the app that forgot orders

*Made up. The arithmetic is real.*

## 1. The complaint

An app for technicians. They fill in a report at the customer, with photos and a signature. "Now and then a report is gone. Always the long ones."

212 technicians, about 900 reports a day. Reported: 3 to 5 a week. In the log of the server: nothing. Of course: nothing arrived.

## 2. Where can it get lost?

The way of a report:

```
typing -> @State in the view -> button "Send" -> network -> server
```

Between the first letter and the button, it exists **only in the memory of this one view**. What ends a view?

| What | How often |
|---|---|
| Kill by the system, because the camera needs memory | With many photos. "Always the long ones" |
| Call, other app for 20 minutes | Each day |
| Battery empty | Winter |
| No network in the cellar: "Send" shows an error, and "back" throws it away | Cellar! |

Measured: on a phone that is four years old, 11 photos, camera opened: killed in 3 of 5 tries. In the office with the newest phone: never.

## 3. How many really?

The app gets one line: at the start of a report, and at sending, each a count with a random number. After a week:

| | |
|---|---|
| Begun | 6,610 |
| Sent | 6,301 |
| Thrown away by button | 214 |
| **Disappeared** | 95 |

95 a week, and not 3 to 5. Most people had simply typed it again, at home in the evening.

## 4. Repair

**Save with each change.** SQLite (GRDB), table `draft`. Text after 0.5 seconds of silence, each photo at once, as a file.

```swift
@MainActor @Observable
final class ReportModel {
    private(set) var draft: Draft
    private let store: DraftStore
    private var saving: Task<Void, Never>?

    func change(_ edit: (inout Draft) -> Void) {
        edit(&draft)
        saving?.cancel()
        saving = Task { [draft, store] in
            try? await Task.sleep(for: .seconds(0.5))
            guard !Task.isCancelled else { return }
            await store.save(draft)
        }
    }
}
```

And when the app goes to the background: save at once, without waiting.

**Photos**: 12 megapixels in memory are 48 MB. 11 of them: 528 MB. That is why it was killed. Now: written as a file at 2,000 pixels (about 600 KB), and only small pictures on the screen (320 pixels, 0.4 MB).

**Sending is no button anymore, but a state**: `draft -> ready -> sent`. A background `URLSession` sends it when there is network. Each report carries a number from the phone, so that the server takes a double one only once.

## 5. Test

| Test | Before | After |
|---|---|---|
| Old phone, 11 photos, camera | 3 of 5 lost | 0 of 20 |
| Airplane mode, send, kill the app, network on | Lost | Arrives after 40 s, **without** opening the app |
| Battery out (phone switched off hard) | Lost | At most the last half second |
| Sent twice | 2 reports | 1 |

## 6. Release

Staged, 1% first. On the second day: crash at 4 people. Migration: an old version had a table with the same name, from a trial in 2023, that nobody remembered. Stopped at 2%. Repaired, tested with the databases of **all** 7 versions still in use. Out again.

After two weeks: disappeared 0 of 13,400.

## 7. What nobody had expected

Reports got **longer**: on average 2.1 photos before, 4.3 now. People had learned to keep it short, because long ones disappear.

## What to notice

- "Always the long ones" was the hint to the memory.
- 3 to 5 complaints were 95 losses. People are patient, and say nothing.
- The staged release caught the table of 2023 at 4 people, and not at 212.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

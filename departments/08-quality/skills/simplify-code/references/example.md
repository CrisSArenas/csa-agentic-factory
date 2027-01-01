# Example: 212 lines for three kinds of messages

*Made up, to show the way. The program and the numbers are invented.*

## The start

An agent built notifications: mail, text message and a message in the app. It works. For one more field, a colleague needed half a day and eight files.

**In two sentences:** When an order changes its state, the customer gets a message. Which way is used stands in the settings of the customer.

## Weight

| File | Lines | What it does |
|---|---|---|
| `notifier_interface.py` | 18 | Interface |
| `notifier_factory.py` | 31 | Chooses by a text |
| `base_notifier.py` | 44 | Repeats, log, switch `dry_run` |
| `email_`, `sms_`, `app_notifier.py` | 3 x 27 = 81 | One call each |
| `notification_manager.py` | 38 | Calls the factory |

Sum: 18 + 31 + 44 + 81 + 38 = 212 lines in 7 files. For one message you read six of them.

## Asking for the reasons

- **Factory:** the settings know exactly three values.
- **`dry_run`:** never set to true in the project. Searched in the pipelines too: the test system sets it through an environment variable! So it is used, and it stays.
- **Repeats:** three tries with a waiting time. Commit text: "provider fails at midnight". Stays.
- **A strange `if`** in the text message: numbers that start with `00` are not sent. Reason unknown. In the history: "double messages abroad, ticket 311". Stays, with a test and this reason.

## The net

There were tests for sending a mail, and nothing else. Six recording tests were added: each way, all three tries fail, `dry_run`, number with `00`, unknown way in the settings. The last one showed something: an unknown way is silently ignored. Strange, but this is today's behavior. Written down as a question for the owner.

Trial: waiting time taken out. One test red. Good.

## The steps

| Commit | Step | Lines after |
|---|---|---|
| 1 | Delete the interface, nobody checks it | 194 |
| 2 | Replace the factory by a small table | 168 |
| 3 | Three classes become three functions | 104 |
| 4 | Manager and base become one function `notify` | 66 |
| 5 | Leave early in `notify` | 61 |

After each one: all tests green. Step 4 was red at first, because the log message had changed, and an alarm looks for exactly this text. Taken back, text restored, done again.

## The result

```python
SENDERS = {"mail": send_mail, "sms": send_sms, "app": send_app}

def notify(customer, event):
    send = SENDERS.get(customer.channel)
    if send is None:
        return                      # as before. Question 1 to the owner
    if DRY_RUN:
        log.info("dry run: %s %s", customer.id, event.kind)
        return
    with_retry(lambda: send(customer, event), tries=3)
```

61 lines in 2 files instead of 212 in 7. For a new field: one place instead of eight.

## Hand back

```
Behavior:    the same. 6 recorded cases, all tests green
Smaller:     212 -> 61 lines, 7 -> 2 files
Kept:        repeats (ticket), dry_run (test system), "00" numbers (ticket 311)
Found:       unknown channel is silently ignored. Repair?
Not touched: texts of the messages
```

The owner said about the question: "Write an error to the log." This came as its own change, one line and one test.

## What can be learned

- Of four strange things, three had a good reason. Without asking, two of them would have been deleted.
- The red test in step 4 was worth more than all green ones: an alarm would have fallen silent.
- Nothing clever was needed. Nearly all the gain came from deleting.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Playbook: fix a bug

**Result:** the cause is fixed, proven and locked with a test.

## Say this to begin

```
Use the fix-bug playbook. WHO sees WHAT, since WHEN. Expected: WHAT SHOULD HAPPEN.
How I saw it: STEPS, NUMBER, MESSAGE. Last change I know of: WHAT.
Show me the fault with one command before you repair anything.
```

"It does not work" is not enough. One number, one time and the exact message save an hour.

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Is it hurting users now? Limit the damage first | `incident` | The signal is normal |
| 2 | Make it fail on command | `debugging`, `debugger` | One command shows it |
| 3 | Find the cause | `debugging` | You can turn the bug on and off |
| 4 | Write the failing test | `test-first` | Red for the right reason |
| 5 | Make the smallest fix at the source | `build` | Green |
| 6 | Look for the same mistake elsewhere | `variant-hunt` | Each match has a decision |
| 7 | Review | `review-code` | Ready |
| 8 | **Ask:** release? | `ship` | The real system was checked |
| 9 | Could it have been impossible? | `learn` | One improvement, or a clear no |

**Was it a security bug?** Use `prove-patch` after step 5, and keep the details private until users have the fix.

## The rule that saves the most time

**No repair before step 3 is done.** You have the cause when you can switch the fault on and off on purpose. Everything earlier is a guess, and a guess that seems to help is the most expensive kind, because the real fault comes back on a Saturday.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| "It happens only sometimes" | Time, order, or two at once | Run it 50 times and count. Look for the difference between good and bad |
| It cannot be repeated here | Other data, versions or load | Compare the two places, one difference at a time |
| Three repairs did not help | The picture is wrong | Stop. Give it to a fresh agent, without your theory |
| The test is green at once | It tests something else | Take the repair out. It must turn red |
| The repair is an `if` at the end | The wrong value is made elsewhere | Follow the value back to where it begins |
| The fault is gone, "by itself" | It is hiding | Write down what you know, and add a log line for the next time |

## Do not forget the damage

A bug that is repaired today has often left something behind: wrong rows, missing mails, double orders. Ask in step 6: since when, how many, and what do we do about them? For old data: `backfill`. For customers: the truth, short, with what you have done.

## The smallest version

For a typing error or a wrong color: repair, look at it, review. No playbook.

## What you have at the end

One sentence with the cause, a test that was red, the smallest change that turns it green, and a decision for each similar place.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

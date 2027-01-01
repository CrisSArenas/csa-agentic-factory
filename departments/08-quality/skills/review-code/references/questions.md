# Questions for each side

Do not answer all of them for every change. Choose by what the change touches, and write down which sides you left out.

## The seven sides

| Side | Ask | How to check |
|---|---|---|
| Goal | Does it do what was asked? What does it do beyond that? | Put each part of the goal next to a line |
| Correct | Empty, one, many, huge, negative, twice, in the wrong order? | Take one value and follow it by hand |
| Failure | What if the call is slow, fails, or succeeds but the answer gets lost? | Read each call to the outside, and ask "and then?" |
| Safe | Who may do this? Where does the outside value end up? | From the entrance to the query, page, file or command |
| Data | Can old data still be read? Can the old version read the new data? | Look at migrations and saved formats |
| Tests | Would a test fail if I took this line away? | Take it away and run them |
| Simple | Which part could go without anybody noticing? | Search for users of each new option |

## By kind of code

**Changes with money or stock.** Is the amount a whole number of cents? Who rounds, and how often? What happens when the same request arrives twice? Is the check in the same transaction as the change?

**Several things at once.** Between "look" and "act", can somebody else change it? Is there a unique rule in the database, or only an `if`? Are locks always taken in the same order?

**Lists and queries.** Is there a query inside a loop? Is there a limit for the number of rows? Is the order fixed when pages are used? Does the filter for the customer stand on every query?

**Time.** Which time zone is saved? What happens on the day with 23 or 25 hours, on 29 February, at the end of a month? Does the test use the real clock?

**Screens.** What is shown while loading, when empty, and after an error? What happens on a double click? Does it work with the keyboard?

**Background jobs.** May the job run twice? Where does it continue after a crash? Who notices when it does not run at all?

**Settings.** What is the default when the value is missing? Is a wrong value refused at the start, or discovered at night?

**Outside services.** Is there a time limit? Are repeats limited, with growing waits? Is a repeat safe for writing calls?

## Signs worth a second look

| You see | Ask |
|---|---|
| `catch` with nothing in it | Who hears about the error? |
| A default that changed | Who relied on the old one? |
| A test whose expected value changed | Was the old value wrong, or is the new code wrong? |
| A copied block with a small difference | Was the difference intended? |
| `if (x)` where `x` may be 0 or an empty text | Is 0 a valid value here? |
| A new general helper with one user | Is the second user real? |
| A comment that explains a trick | Is the reason still true? |
| A repeated number, such as 86400 | Same meaning in both places? |

## Code from agents

Agents write code that looks tidy. Look especially for functions that do not exist in the installed version, a test that repeats the code, an error that is caught so that the run turns green, changes outside the order, and a second solution for something the project already has.

## When you find nothing

Say which three places you followed by hand, and with which values. "I found nothing" is only useful together with where you looked.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

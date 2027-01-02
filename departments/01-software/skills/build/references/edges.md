# What one forgets

Go through the list for **your** change. Mostly three or four lines fit. These are the ones from which faults come.

## Inputs

| | |
|---|---|
| Empty, only spaces, missing, `null` | A missing value and an empty one often mean different things |
| One, many, one too many (page 2, 101st) | The last page and the page after it |
| Very long, very large, negative, 0 | Limits belong to the border, with a clear message |
| `O'Brien`, `ß`, emoji, from right to left | Names of real people break real programs |
| Dates: last day, summer time, 29 February, other zone | Use a date that exists only in some years |
| Money: cents, rounding, other currency | Calculate in cents, round once, at the end |
| In another order than expected | The second answer arrives before the first |
| Hostile: HTML, SQL, `../`, formulas `=...` in exports | Check at the entrance, escape at the exit |

## Twice, and at the same time

- Clicked twice, sent twice, job runs twice: a key, or a unique index
- Two change the same thing: who wins? A version number, and a clear message
- First looked, then done: in between it has changed. In one step (`UPDATE ... WHERE state = 'free'`)

## Others

Each call to something outside: time limit, what if it refuses, what if it comes late, what if it answers rubbish, may it be repeated? Not inside of a transaction.

## Rights

| Question | |
|---|---|
| Who is it? | Login |
| May this person do **this**? | Role |
| Does **this record** belong to them? | The one that is forgotten. At each access by id, on the server |

Test it with a second user. Each time.

## State

- Empty at the beginning: first user, no data
- Old data: do they fit the new rule? Do old records have the new field?
- Old versions of the program run during the release beside the new one
- What remains when it breaks off in the middle?

## Seen by people

Loading, empty, error with a way out, no right. Nothing that was typed gets lost. Keyboard. Small screen. Long words.

## In running

- Does one see in the log what happened, without secrets and personal data?
- New setting: is there a default, and is it in production?
- How is it switched off?
- Does it get slow with 100 times as much?

## Left over

Translations, documentation, example settings, permissions in the pipeline, old code that is now no longer called.

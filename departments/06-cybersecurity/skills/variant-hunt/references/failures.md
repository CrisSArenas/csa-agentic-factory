# When the hunt goes wrong

| Sign | Cause | Do |
|---|---|---|
| Search does not find the original | Too exact, wrong language, generated | First make this right. Without it, no result counts |
| 900 hits | Jumped too far | Back one step. Sort by danger: reachable from outside first |
| 0 more | Really alone, or search too narrow | Two other searches, one by structure, one by the belief. Then "none found, searched: ..." |
| Each hit needs an hour | Flow is complicated | Ask the other way round: what comes from outside at all? |
| Many "safe, because checked above" | True for each caller? | Look at **all** callers. Better: check down where the data are |
| Three people judge differently | Cause is unclear | Write the sentence anew |

## Too many real ones

60 places. Not 60 tickets. First: can it be solved in one place (query, library, guard in front)? Then make dangerous ones smaller today, move the others in portions, number may only fall (`refactor`, large moves). Rule in the pipeline from today on, so that no 61st one comes.

## Only those that the tool finds

Rule in the pipeline gives a good feeling. What does it **not** see? Write three forms that it misses into its description. Somebody will read that.

## Rule annoys

False alarms: 30%. Then people switch it off everywhere. Make it narrower, give the good alternative in the message ("use `loadOwned()`"), exception with a reason in the code.

## It comes again

In spite of the rule, in another form. Then the building is the problem: the unsafe way is easier than the safe one. Turn it round: safe function short and well known, unsafe one with a long ugly name (`loadWithoutOwnerCheck_reasonRequired`).

## It was already used

While hunting, you see in the log that one of the siblings has been used. Stop, `security-incident`. Hunting goes on in parallel, by somebody else.

## Nobody has time

Hunting costs 2 to 8 hours. The find was there, a tester found it in a day, and the next one will search for siblings **first**: everybody does that. So it is the cheapest hour of all.

## Write down

What was searched with which pattern, in which places, in which commit. In half a year, somebody asks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

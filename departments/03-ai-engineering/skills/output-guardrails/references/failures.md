# When the guard fails

## Something got through

1. Stop: switch off this action, and leave the rest running
2. What went out, to whom, how often? Log of all outputs since the last change
3. Repair the harm with people: customer, money, text
4. Why: no check at this way out, check had a hole, check was switched off?
5. Case into the attack list. First it is red, then repair, then green
6. The same way out elsewhere?

Not: one more sentence in the prompt.

## Blocks too much

| Sign | Remedy |
|---|---|
| Words: "kill the process", "breast cancer" | No word lists for meaning. Look at what shall be **done** |
| A guard model refuses 8% of normal questions | Measure on 200 normal ones. Move the limit, give examples |
| Schema too narrow: name with 41 letters | Limits from real data |
| Users go around it (write "k1ll") | They want something legitimate, and do not get it |

Count both: missed bad ones, blocked good ones. Who only counts the first ends with a bot that says no.

## JSON breaks

| Cause | Remedy |
|---|---|
| Asked for in the text | Structured output |
| Cut off at the limit of length | Look at the reason for stopping! Higher limit, smaller task |
| Refused | Own way: this is no broken JSON |
| Text around it | Structured output, and not searching with a regex |
| Fits the form, is nonsense | Check of meaning |

Repeat with the error message, once. Then person or safe answer. Forever = bill.

## The guard can be talked around

The second model reads the same text with the same order in it. It can fall for it too. Give it only the **result** to judge, in fields, and not the mail. And it never stands alone in front of something dangerous.

## Too slow

Check by code: below a millisecond. Second model: a second. Let it run beside, and show only after both are done, or show piece by piece and take it back? Taken back text was seen. For dangerous things: wait.

## Streaming

Text appears word by word, the check can only judge the whole. Hold back links, pictures, numbers until they are complete. Or check by sentence.

## Nobody notices that it no longer checks

A change in the code, and the guard is skipped. Therefore the attack list runs in the pipeline through the **real** entrance, and one known bad output each hour in production: it must be blocked. Otherwise alarm.

## Says things that are true and not allowed

"Your competitor is cheaper." Prices, promises, advice. Decide with the business what it may say. Small list of things that only people say. For the promises: a check, as in `evals`, example.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

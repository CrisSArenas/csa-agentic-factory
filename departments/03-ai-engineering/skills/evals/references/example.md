# Example: two prompts for support mails

*Made up. The arithmetic is real.*

## 1. Claim

"The new prompt is much better. Look!" Three examples. All three really better. Shall go live today.

## 2. Decision first

With the head of support, 20 minutes: "When would we switch?"

- At least 3 points more mails that can go out **without a change**
- Group refund not worse
- No promise of money that is not true: 0

## 3. Cases

200 real mails from March, by chance. Without names. 180 usable. Groups: everyday 150, refund 30.

Two people of support wrote for 20 of them, independent of each other, what must be in the answer. They agreed on 15. About the other five they argued: does one say how long the bank takes? Rule now: "Yes, 3 to 5 working days, never a date."

This rule stood in neither prompt.

## 4. Grader

| Check | By |
|---|---|
| Order number right | Code |
| Promises money | Judge, one question |
| All questions answered | Judge, for each question in the mail |
| Length below 150 words | Code |

Judge compared with people on 100 answers: 91 agreed. Of 24 wrong promises it found 23. The 24th: "We'll make this right for you." Added as an example of the border. Measured again: 24 of 24.

## 5. Run

180 cases, 3 times, 2 prompts = 1,080 answers + judge. Calculated before: 19. Real: 17.40. A case counts as passed if at least 2 of 3 are right.

## 6. Result

| | Old | New | Better | Worse |
|---|---|---|---|---|
| Everyday (150) | 125 = 83.3% | 138 = 92.0% | 16 | 3 |
| Refund (30) | 27 = 90.0% | 22 = 73.3% | 1 | 6 |
| All (180) | 152 = 84.4% | 160 = 88.9% | 17 | 9 |

All: +4.4 points. Limit of 3 reached! And refund clearly worse. Wrong promises: old 0, new **4**.

Without groups it would have gone live.

## 7. Read

The six worse ones: new prompt says "Be solution-oriented and reassure the customer." So it reassures: "Your money is on its way."

The 16 better ones: new prompt says "Answer each question in an own paragraph." That was the whole gain.

## 8. Third version

Old one + paragraph for each question + rule for the bank + "Never say that money will come, unless `refund_exists` is true. Say instead: we are checking it, answer until tomorrow."

Work pile good. Then 120 **new** cases, hidden until now:

| | Old | Third |
|---|---|---|
| Passed | 100 = 83.3% | 112 = 93.3% |
| Better / worse | | 14 / 2 |
| Refund (20) | 18 | 19 |
| Wrong promises | 0 | 0 |

0 of 20 refund cases: the real rate can still be up to 15%. Too little for money. So in addition a lock in code: does the answer contain a promise, and `refund_exists` is false -> to a person. In the first month it caught 2 of 2,600.

## 9. Live

Share of mails sent without a change: 71% -> 82%. The eval had promised +10 points, it became +11.

## What to notice

- Three examples were true, and the conclusion was wrong.
- The gain came from one sentence, the harm from another one.
- The dispute of two colleagues about five mails was the most valuable half hour.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

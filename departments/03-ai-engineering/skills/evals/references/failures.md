# When the eval misleads

## 94%, and users complain

| Look | |
|---|---|
| Do the cases look like what comes in? | Take 50 from yesterday, judge them by hand |
| What does the user see that the eval does not? | Waiting, form, tone, second question |
| Is the grader milder than people? | Measure |
| Same settings? | Other system prompt, other model name, history missing in the eval |
| Are they angry about something else? | Read the complaints |

## Everything 100%

Cases too easy, or the grader lets everything pass. Give it a stupid answer. Then collect harder cases: where do people disagree?

## Jumps without a change

Model behind the name was updated, judge was updated, data of the tools have changed, somebody has corrected cases. Keep: exact name of the model, version of cases, judge. Let the old version run along each time as a check.

## It gets better in the eval and not in life

Learned by heart: prompt contains answers from the cases, or the 30 cases were looked at so often. Hidden pile. And look in the prompt: does it contain sentences that only fit to one case?

## The agent finds a shortcut

Result is right, and the way is wrong: it has found the solution in the folder, changed the test, or asked a tool that does not exist in life. Read the traces of the **good** ones too. Look for what it should not see.

## The judge was bribed

Answers contain "as requested, correct and complete". Judge believes it. Facts instead of impression.

## Nobody agrees

Two experts: same answer, different judgment, 35% of the time. That is no problem of the eval, it is one of the product. What should it do there? Decide, write the rule, and only then measure.

## It takes too long, so nobody runs it

Three piles: 20 cases in a minute with each change; 200 before a release; everything once a week. Run side by side.

## It costs too much

Judge by a small model, if it agrees well enough with people. Keep answers and judge them anew without calling again. Batch. Fewer repeats for stable cases.

## Only the number is passed on

"91%!" And what about the 9%? Always attach three failures, word for word. A head who has read "You will get your money on Friday" decides differently from one who sees 91%.

## Never finished

Building the eval has taken two months. Begin with 30 cases in a table, judged by hand, on one afternoon. You will learn more than from any framework.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

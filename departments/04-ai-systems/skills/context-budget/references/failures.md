# When the window is the problem

| Sign | Cause | Remedy |
|---|---|---|
| Rule from the top is ignored | Lies 100k tokens back | Check by code. Or repeat it at the end |
| Uses an old version of a file | Both versions in the window | Read again before changing. New window |
| Reads the same file for the fourth time | Result was thrown away, or not found | Notes: "module X: does Y, entrance line 40" |
| Mixes customer A and B | Two jobs in one window | One job, one window |
| Long answers about what it has done | | Ask for short ones. They are read again each time |
| Suddenly different after "compressed" | Something is missing in the summary | Notes with fixed fields |
| Worse since 12 new skills | Descriptions compete | Take away. Measure |
| Helper gives back nonsense | Order without knowledge | Goal, place, form, what is already known |
| Helper gives back 8,000 tokens | No limit | "At most 20 lines" |
| Cut off in the middle | Output limit, and not the window | Look at the reason for stopping |

## Is it the window at all?

Give the same step to a fresh agent with only what is needed. Does it do it right? Then yes. Does it err too? Then job, tool, or model.

## Taken away too much

After shortening the rules, something happens that was good before. Which line was it? Back, **with the reason beside it**. Therefore shorten in three steps, and after each one run the cases.

## The one number

"Limit was 4,500, in the summary stands 'a limit'." Numbers, names, paths, decisions are never retold. They are copied.

## Window is large, answer is bad

More text does not make it cleverer. Order it: most important at the beginning **and** end, marks with names around each document, question at the end. And take half away.

## Everything into a helper

Ten helpers, each knows a piece, nobody knows the whole. The one who decides must have read the important thing itself.

## A skill is installed, and nobody uses it

300 installed "for all cases". Each costs its description, each step. What was opened in the last month? Keep these.

## Never begins anew

People hold on to a long session: "It knows so much by now." Mostly it knows the wrong attempts. Notes, new window, and it is better within minutes.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# When the proof does not work

| Sign | Cause | Do |
|---|---|---|
| Test is green on the old version | Goes another way than the attacker. Same user. Data do not exist (404 for the wrong reason) | First show the normal access of A, then B with **the same** number |
| Red, but with error 500 | Test is wrong, or there is a second fault | Read the message |
| Red, green, and green again without the repair | Something else has repaired it: data, library, setting | Find out what. Perhaps it only hides |
| Cannot be repeated | Time, load, version, setting in production | See `debugging`, sometimes |
| Repair breaks customers | They used the hole, without knowing it (common links) | Talk, short transition only for known ones, with an end |
| Three places repaired, a fourth one appears | Cause is further down | One check at the data |
| Repair slows everything down | Check for each row | One query with the owner in it |

## "The scanner no longer shows it"

It searches for the old pattern. Nothing more. Only the test counts.

## "It cannot be exploited in practice"

Perhaps. Then write why, and who says so. And often the repair is shorter than the argument.

## Cannot be repaired quickly

Make it smaller: function off, limit, rule in front, only for logged in ones. Say that it is a bandage, with a date. Test the bandage too: it is often easier to get around.

## Third attempt

Two repairs were passed. Stop. Somebody with fresh eyes, who only gets the cause and the code, and not your attempts. Mostly the rule does not belong where you are repairing.

## The reporter disagrees

They say: still there. Ask for the exact steps, try **before** you answer. They are often right, and they have spent time on your product.

## Test reveals the hole

It lies in the public collection, and the version is not out. Keep it in the closed branch. Commit it after the notice.

## Who confirms?

Not the builder. Small team: the other one. Alone: a fresh agent with only the sentence of the cause and the repaired code: "Get around it."

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

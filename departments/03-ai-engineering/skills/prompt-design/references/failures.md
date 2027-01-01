# Sign, cause, remedy

First read ten wrong answers. Then ask: would a person with only this prompt have done it better?

| Sign | Mostly | Remedy |
|---|---|---|
| Invents | No way out, or the knowledge is missing | `unknown` allowed, facts given, place demanded |
| Says `unknown` too often | Way out too attractive | Example in which it is hidden and still there |
| Form is sometimes broken | Asked for in the text | Structured output, schema |
| Introduction: "Sure! Here is ..." | | Schema, or "begin directly with the first sentence" |
| Too long | "detailed" or "complete" stands in it | Number of sentences, for whom |
| Follows a rule, ignores another | They collide | Say which wins. Or cut |
| Copies the example | All alike | Different ones |
| Good for short ones, bad for long ones | The important thing is in the middle | Question to the end, cut it up |
| Different each time | Border unclear | Two people: same opinion? Decide, example |
| One change, and others break | Patch on patch | Write it anew from the cases |
| Was good, now bad | Model changed, input changed | Same cases, old and new |
| Too careful, refuses | Sounds dangerous | Explain the context truly: who, what for, allowed how |
| Cannot do it, whatever you write | Task too large, model too small | Split, other model, code |

## Too many rules

Signs: more than about 30 lines of rules, "VERY IMPORTANT" three times, nobody dares to delete. Do it: collect the cases behind the rules. Write a new prompt in 10 lines. Run. Add only what a case demands.

## Moving to another model

1. Cases run with the old one: baseline
2. Same prompt on the new one. Read
3. Take **away** what was written for the weaknesses of the old one: shouting, "think step by step", repetitions
4. Settings: some no longer exist (fixed budgets for thinking, temperature, begun answers). Look them up
5. Only then adapt

## It gives away the prompt

Assume that everybody can read it. Nothing secret in it: no keys, no names of customers, no "the real limit is 500". Rules that must hold are in code.

## The prompt is not the problem

After five tries without progress, stop. Is the right knowledge in there? Is the case decided at all? Do people agree? Would a table in the code be enough? Show the best result and the kind of remaining mistakes, and let the one responsible decide.

## Nobody knows which one is live

Prompt in a web page, in the code, in a table. One place, version, and the version goes into each log line.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

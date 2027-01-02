# Your first day

Six small jobs, one after another. Each takes a few minutes of your time, and each one is useful alone. You can stop after any of them.

You have installed the factory as described in [getting started](getting-started.md). You write to your agent in normal sentences. The texts below are only a beginning.

## 1. See whether everything is ready

With the tool in your project:

```
python .factory/factory.py doctor
```

Each line begins with `ok` or `MISSING`, and for what is missing it says what to do. With plugins you do not need this. Ask your agent: "Which skills of csa-factory-floor do you see?"

## 2. Ask a question about your own project

> Use the start skill. I do not know this project well. What does it do, how do I start it, and which part is the most fragile? Change nothing.

You see here how the factory works: it chooses the smallest way. For a question, that is an answer, and no plan.

**Look at:** does it name files that you can open? If it only speaks in general, ask: "Where did you see that?"

## 3. Let it look at something that you wrote

> Use the review-code skill for my last commit. At most five points, each with proof. What did you not check?

**Look at:** is there an input that breaks it, or only an opinion? A proven point is worth ten "maybe". The last answer, what it did not check, is the most honest part.

## 4. Repair one real fault

Take a small one that annoys you.

> Use the debugging skill. When I CLICK HERE, I see THIS, and I expected THAT. Show me the fault with one command before you repair anything.

**Look at:** was there a test that was red before and is green now? Ask to see both.

## 5. Build one small thing

> Use the new-feature playbook. Customers should be able to ONE THING. Not included: EVERYTHING ELSE. Show me the plan first.

**Look at:** the plan. Is there something in it that you did not ask for? Say it now. It costs one sentence here, and an hour later.

## 6. Protect one thing

> Use the exposure-review skill. What of this project can be reached from the internet, and who needs it?

Or, if your app has customers:

> Use the access-design skill. Try in a copy whether customer A can see something of customer B. Use invented people.

## What you know now

| You have seen | So you can |
|---|---|
| It asks before things that cannot be undone | Let it work without watching each step |
| "Done" comes with a command and its output | Ask for it whenever it is missing |
| A skill is opened by its name | Say the name when you know it, and `start` when you do not |
| It says what it did not do | Decide whether that matters |

## The second day

- Write your test command into `.factory/config.json`, so that the tool can check by itself
- Write three sentences into your `AGENTS.md`: how to start the project, what must never happen, who decides
- Choose one [playbook](../playbooks/README.md) for something you really need this week

Something did not work? [Solving problems](problem-solving.md). A word you do not know? [Words](words.md).

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

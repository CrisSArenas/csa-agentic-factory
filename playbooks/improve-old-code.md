# Playbook: improve old code

**Result:** the part you need to change is understood, protected and simpler. Not everything, only that part.

## Say this to begin

```
Use the improve-old-code playbook for FOLDER OR FILE.
Afterwards it should be easier to WHAT (the next change we really plan).
Behavior stays exactly the same. Show me the tests that protect it first.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Say why. What should become easier? | `interview` | One sentence |
| 2 | Draw how it works today | `architect` | Someone who knows it agrees |
| 3 | Protect today's behavior with tests | `test-engineer` | Breaking it turns a test red |
| 4 | Find the risks | `security-audit` for this part, `dependency-risk` | Known and ordered |
| 5 | **Ask:** repair strange behavior, or keep it? | owner | Decided and written down |
| 6 | Change in small steps | `refactor` | Green after each step |
| 7 | Remove the old way | `simplify-code` | Only one way is left |
| 8 | Write down what you learned | `decision-log`, `docs-sync` | The next person starts quicker |

**Stop when** the goal of step 1 is reached. Old code that works and that nobody touches can stay old.

## Two hats

While you tidy up, nothing new is added. While you add something, nothing is tidied up. One change, one hat. As soon as both are mixed, nobody can see in the review which line changed the behavior.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| A branch lives for three weeks | The steps are too large | Cut it so that each part can be merged on the same day |
| "Let's write it new" | The old code hides 200 decisions nobody wrote down | First record what it does today. Then decide with numbers |
| Tests break with every step | They test how it works, not what it does | Replace them by tests at the entrance |
| A strange line is removed, and a customer calls | It was a rule, not a mistake | `git log -S "the line"` before you touch it |
| It is cleaner, and not simpler | A new layer was added | Count: fewer files to open for the next change? If not, take it back |
| Nobody uses the new way | The old one still exists | Step 7. Two ways are worse than one old one |

## How far?

Ask after each step: is the change that we planned easy **now**? Then stop, and make that change. The best time to tidy up is in the hour before the next feature, in the place where it will go.

## What you have at the end

Tests that describe today's behavior, a smaller and clearer part, one way instead of two, and the planned change, done. And a note about the strange things you found and left on purpose.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

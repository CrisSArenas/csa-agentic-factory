# Playbook: improve old code

**Result:** the part you need to change is understood, protected and simpler. Not everything, only that part.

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

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

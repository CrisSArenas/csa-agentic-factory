---
name: browser-check
description: "Opens the real app in a browser and proves that a flow works, with evidence. Use after any change that users can see, or before saying that a screen is finished."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Browser check

## When to use

- A screen or flow was changed.
- Tests pass, but nobody has looked at it.

## Steps

1. Start the app and wait until it answers.
2. Open the page with a browser tool the agent has. If there is none, give the owner exact steps to check by hand, and say that it was not checked.
3. Do what the user would do: click, type, submit, go back, reload.
4. Check the console and the network for errors.
5. Try one wrong input and one double click.
6. Repeat on a narrow screen.
7. Save screenshots of the important moments.
8. Close what you started.

## Done when

- The flow was done from start to end.
- There are no new console errors.
- Evidence is attached: pictures or exact observations.

## Common mistakes

- Saying "it should work" after reading the code.
- Checking only the page that changed, and not the step before and after.
- Using a real customer account.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

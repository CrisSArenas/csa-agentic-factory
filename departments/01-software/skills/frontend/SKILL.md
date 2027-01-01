---
name: frontend
description: "Builds interfaces that are clear, consistent and complete in every state. Use when creating or changing screens, components or forms."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Frontend

## When to use

- Anything a user sees or clicks.

## Steps

1. Say who uses the screen and the one thing they came to do.
2. Reuse the colors, sizes and components of the project. If there are none, define a few first.
3. Order the page by importance. One main action per screen.
4. Write the real words early. Real text changes the layout.
5. Build every state from the list below.
6. Test with a keyboard, a narrow screen and 200% zoom.
7. Look at it in a browser with the `browser-check` skill.

## States people forget

- Loading, and loading that takes too long
- Empty, with a hint about what to do next
- Error, with a way to try again and nothing lost
- Very long names, no picture, one item, a thousand items
- No permission
- Clicked twice

## Looks like nobody designed it

Everything centered, every box the same, five font sizes, gray text on gray, effects on everything, a button called "Submit". Fix it with fewer sizes, more space between groups, strong contrast, and words that say what happens: "Save changes".

## Done when

- A new user can do the main thing without help.
- All the states were seen, not imagined.

## Common mistakes

- Designing only with perfect example data.
- Showing an error only with color.
- Losing what the user typed after an error.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

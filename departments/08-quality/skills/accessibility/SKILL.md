---
name: accessibility
description: "Makes an interface usable with a keyboard, screen reader, zoom and different eyesight. Use when building or reviewing anything people see and click."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Accessibility

## When to use

- New or changed screens, before release.

## Steps

1. Run an automatic checker, such as axe or Lighthouse. It finds only a part of the problems.
2. Put the mouse away. Do the main task with the keyboard only.
3. Check that you always see where you are, and that you never get trapped.
4. Turn on a screen reader, and do the main task again.
5. Zoom to 200% and 400%. Nothing may disappear.
6. Check contrast, and that color is never the only sign.
7. Turn on reduced motion.
8. Fix what blocks people first.

## Most common repairs

- Use a real `<button>`, not a clickable `<div>`
- Each input has a visible label
- Errors say what is wrong, next to the field, and are announced
- Pictures have a description, or an empty one when they are decoration
- Headings are in order and describe the page
- Text contrast is at least 4.5 to 1, and 3 to 1 for large text

## Standard

WCAG 2.2, level AA, is the usual goal. Look up the exact rule when you are not sure.

## Done when

- The main task works with the keyboard and with a screen reader.
- The automatic checker finds no serious problem.

## Common mistakes

- Trusting the automatic score alone.
- Adding many `aria` attributes instead of using the right element.
- Removing the focus outline because it is "ugly".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

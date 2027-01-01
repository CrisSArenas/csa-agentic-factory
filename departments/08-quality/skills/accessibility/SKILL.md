---
name: accessibility
description: "Makes an interface usable with keyboard, screen reader, zoom, touch and different eyesight, measured against WCAG 2.2 level AA: automatic check, keyboard walk, screen reader, zoom, contrast, motion, then repairs in order of who is shut out. Use when building or reviewing anything people see and click, before a release, when a customer or law requires accessibility, or when a user says they cannot use the page."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Accessibility

If a button cannot be reached with the keyboard, it is not "a bit worse" for some people. For them it does not exist. That is why this check does not ask "how many points do we get?" but **"who cannot finish the most important task, and where does it stop?"** An automatic checker finds only a part of the problems. It sees that a picture has a description, and not that the description is nonsense.

## When to use

- New or changed pages, forms, dialogs, mails, documents
- Before a release, and when a contract or a law requires it
- A user writes: "I can't get past this point"

Building the page: `frontend`. Look at it in the browser: `browser-check`. Speed: `performance`.

## Safety first

Check in a test system: with keyboard and screen reader, you quickly press "pay" or "delete". Screen recordings can show personal data. Do not promise "fulfils the law": you check the product, and lawyers judge the law.

## Steps

### 1. The most important tasks

Choose three to five: sign in, search, buy, send the form. Check whole ways, and not single pages.

### 2. Automatic check

axe, Lighthouse, or what the project already has. On each state: empty, with errors, dialog open, menu open. Repair what is clear. A score of 100 only means: no simple mistakes.

### 3. Keyboard only

Put the mouse away. Tab, Shift+Tab, Enter, Space, arrows, Escape. Is everything reachable? Do you always see where you are? Does the order make sense? Can you get out again?

### 4. Screen reader

Do the same task by listening. Is each thing announced with its **name**, its **kind** and its **state**? Do you learn about errors and changes? Instructions in [testing](references/test.md).

### 5. Enlarge

200 percent: nothing is missing. 400 percent at a width of 1,280 pixels: one column, and no scrolling sideways. Only larger text: nothing is cut off.

### 6. Eyes

Contrast with `scripts/contrast.py` or the browser tools. Is color the only sign anywhere? Look at it once in gray.

### 7. Movement, time and touch

Does it respect "less motion"? Can moving things be stopped? Does a time limit run out without warning? Are targets at least 24 x 24 pixels, or far enough apart? Is there a way without dragging?

### 8. Write down and order

| Level | Meaning |
|---|---|
| Shut out | Somebody cannot finish the task |
| Hard | Possible, with much effort |
| Annoying | Possible, and uncomfortable |

With the place, who is affected, and the number of the rule. Repair "shut out" first, and in the common component instead of on 40 pages. Samples: [repairs](references/repairs.md).

### 9. Test again and keep it

The same way, the same tools. Then the automatic check into CI, and the keyboard walk onto the list for each release.

## Done when

- The most important tasks work with the keyboard only
- And with at least one screen reader, in a browser that fits it
- At 400 percent nothing is lost
- No open problem shuts somebody out, or the owner knows it, with a date
- It is written down what was not tested

## Common mistakes

- Trusting the score.
- `<div onclick>` with five `aria` attributes instead of `<button>`.
- Removing the focus ring "because it is ugly".
- A widget that promises "accessible with one line of code".
- "We have no blind users." They left at the sign-in page.
- Checking at the end, when the design is finished.

## Files

| Open | When |
|---|---|
| [references/test.md](references/test.md) | Keyboard, screen reader and zoom, step by step |
| [references/repairs.md](references/repairs.md) | Code for the most common repairs |
| [references/failures.md](references/failures.md) | Design, foreign parts, disputes, old products |
| [references/example.md](references/example.md) | An order form that nobody could send |
| `scripts/contrast.py` | Contrast of two colors, with the limits |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

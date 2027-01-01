---
name: frontend
description: "Builds screens that people understand at once: one main thing per screen, real words, all states, keyboard and small screens, calm layout with few sizes and colors, forms that forgive. Use for new pages, forms, lists, dashboards, empty or error states, when a page looks generic or confusing, when users get lost or give up, or when a design must become real in the browser."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Frontend

Nobody comes to look at a page. They come to get something done, mostly in a hurry, and with a thumb. A good screen answers three questions in a few seconds: where am I, what can I do here, what happens if I press this? Looks are in the service of that. And the half of the work that one sees least is the **states**: loading, empty, wrong, forbidden, too long.

## When to use

- Anything that people see or click
- People stop in the middle, call support, click wrongly
- It looks as if nobody had designed it
- A design shall become real

Code of React: `react-apps`. Testing in the browser: `browser-check`. In depth for everybody: `accessibility`. Speed: `performance`.

## Safety first

Building and trying is free. Needs a yes: new packages for the surface, changes at login and payment pages, anything that counts visitors. No dark tricks: hidden costs, hidden "no", fake hurry.

## Steps

### 1. Who, and for what one thing?

"Driver, in the van, one hand: see the next address." Write it at the top. Everything on the page is measured by it.

### 2. Use what is there

Colors, sizes, components, words of this project. None there? Define few: [look](references/look.md).

### 3. Words first

Write the real texts, before the layout. Titles say what it is. Buttons say what happens: "Send invoice", and not "Submit". Long ones too: German, names with 40 letters.

### 4. Order

The most important thing at the top, large. **One** main action. Related things near each other, others apart. What is seldom needed: behind a click, or away.

### 5. Right elements

`<button>` for actions, `<a>` for going somewhere, `<label>` at each field, headings in order. Then keyboard and screen reader work almost by themselves.

### 6. All states

Loading, empty, one, many, error, no right, too long, offline, just saved. List with texts: [states](references/states.md). Draw each one. What you do not draw, the customer discovers.

### 7. Forms that forgive

Few fields. Label above, always visible. Right kind (`inputmode`, `autocomplete`). Check when leaving the field, and not at each letter. Error **at** the field, says what to do. Nothing that was typed is ever lost.

### 8. Small first

360 pixels wide, thumb, 44 pixels for touching. Then larger. 200% zoom. Nothing moves sideways.

### 9. Answer to everything

Within 0.1 s one sees that it was pressed. Above 1 s: progress. Dangerous things: say what exactly will happen, better still: "Undo" for some seconds.

### 10. Look at it

In the browser, with real data, with the keyboard, in the dark. `browser-check`. And let somebody use it who does not know it. Say nothing. Where do they hesitate?

## Done when

- Somebody new does the one thing without help
- Each state was **seen**
- It works with the keyboard alone, at 360 pixels, and at 200%
- No text says something that only insiders understand

## Common mistakes

- Designed with "John Smith" and three articles.
- Error only in red color.
- A text in the field as the only label: gone when one types.
- Five font sizes, four blues, shadows on everything.
- A question "Are you sure?" for everything. Then everybody clicks yes.

## Files

| Open | When |
|---|---|
| [references/look.md](references/look.md) | Sizes, colors, distances, order, what looks cheap |
| [references/states.md](references/states.md) | Texts for empty, error, loading, done |
| [references/failures.md](references/failures.md) | People give up, or click wrongly |
| [references/example.md](references/example.md) | A form with 23 fields |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

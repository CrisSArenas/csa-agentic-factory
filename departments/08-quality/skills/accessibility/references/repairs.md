# The most common repairs

First rule: **use the right element.** It brings keyboard, name and state with it. `aria` only says something, and does nothing.

## Button

```html
<!-- wrong: no keyboard, no kind -->
<div class="btn" onclick="save()">Save</div>

<!-- right -->
<button type="button" onclick="save()">Save</button>
```

It does something: button. It leads somewhere: link with `href`.

## Button with only an icon

```html
<button type="button" aria-label="Delete order 1042">
  <svg aria-hidden="true">...</svg>
</button>
```

"Delete" twenty times in one list helps nobody. Say what.

## Field with error

```html
<label for="mail">Email</label>
<input id="mail" name="mail" type="email" autocomplete="email"
       required aria-invalid="true" aria-describedby="mail-error">
<p id="mail-error">Please enter an address such as name@example.com.</p>
```

- The placeholder is no label. It is gone when you type.
- After sending with errors: move the focus to the first wrong field, or to a summary at the top.
- Do not delete what was entered.

## Say changes

```html
<p role="status" id="message"></p>
```

The place has to exist **before** you write into it. `role="status"` waits politely, and `role="alert"` interrupts. Use the second one only for errors.

## Dialog

```html
<dialog id="confirm" aria-labelledby="confirm-title">
  <h2 id="confirm-title">Delete order 1042?</h2>
  <button type="button" value="cancel">Cancel</button>
  <button type="button" value="delete">Delete</button>
</dialog>
```

Open it with `confirm.showModal()`. Then the browser keeps the focus inside, and Escape closes it. Own solutions have to do all of this by hand.

## Visible focus

```css
:focus-visible { outline: 3px solid #1d4ed8; outline-offset: 2px; }
```

Never `outline: none` without something better in its place.

## Less motion

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; }
}
```

Check then that nothing waits for the end of an animation.

## Pictures

| Picture | Text |
|---|---|
| Says something | What it says: `alt="Sales rose from 10 to 14 million"` |
| Is a link or a button | The goal: `alt="To the start page"` |
| Is decoration | `alt=""`, but the attribute has to be there |
| Diagram | Short description, and the numbers as a table beside it |

## Skeleton of the page

`<html lang="en">`, a helpful `<title>`, exactly one `<main>`, `<nav>`, headings in order without gaps, and a link "Skip to content" at the top.

## Color

Not only "red fields are wrong". Add a text, a sign or a form. In diagrams: also different line styles, or labels directly at the line.

## Own components

Tabs, menus, selection with search, tree. First look for a tested component. If you have to build it yourself, follow the patterns in the [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/), including all keys. A half-built menu is worse than a simple list of links.

## Signing in

Allow pasting and password managers. Do not demand that people solve a puzzle or remember something without offering another way. (3.3.8)

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

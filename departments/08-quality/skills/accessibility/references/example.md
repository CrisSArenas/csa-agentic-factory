# Example: an order form that nobody could send

*Made up, to show the way. The shop and the mail are invented. The contrast values are calculated with `contrast.py`.*

## The reason

A mail: "I am blind and wanted to order coffee. I fill in everything, press Send, and nothing happens." The team had a Lighthouse score of 96.

## The way

Task: put one packet of coffee into the cart and order it. Test shop, Chrome, NVDA.

**Automatic check:** two messages, both about contrast.

**Keyboard:**

| Step | What happened | Level |
|---|---|---|
| Choose the amount | "+" and "-" are `<div>`, not reachable | Hard: typing works |
| Delivery date | Calendar opens, arrows do nothing, Escape neither | **Shut out** |
| Send | Works | |
| After sending | Nothing can be seen at 400 percent. The error is further up | Hard |

**Screen reader:**

- Date: "Edit, blank". No label. Three fields in a row sound the same.
- Send: silence. The error appears in red at the top, and nobody says it.

This was the point where the customer stopped. The form wanted a date, and did not tell him.

**Eyes:** help texts in `#9ca3af` on white: 2.53 to 1. Blue link `#2563eb` on white: 5.16 to 1, good. Required fields only recognizable by a red edge.

## The order

| # | Problem | Who | Rule | Level |
|---|---|---|---|---|
| 1 | Date only with the mouse | Keyboard, screen reader | 2.1.1 | Shut out |
| 2 | Error is not announced | Screen reader, zoom | 4.1.3, 3.3.1 | Shut out |
| 3 | Fields without a name | Screen reader, voice control | 4.1.2, 3.3.2 | Shut out |
| 4 | "+" and "-" | Keyboard | 2.1.1 | Hard |
| 5 | Gray help text | Weak eyesight, sun | 1.4.3 | Hard |
| 6 | Required only by color | Color blindness | 1.4.1 | Hard |

## The repairs

1. Calendar removed. In its place `<input type="date">`, and above it the three next delivery days as radio buttons. Most people only want "as soon as possible" anyway.
2. After sending with errors: a summary with the heading "2 entries are missing", focus on it, each entry is a link to its field.
3. Real `<label>` for each field. This was one change in the shared component, and 31 other forms got better with it.
4. `<button>` with `aria-label="One more"`, and the new amount is announced.
5. `#6b7280`: 4.83 to 1.
6. "(required)" as text.

Code: 140 lines added, 410 removed, because the calendar is gone.

## Again

Whole way with the keyboard: 1 minute 50. With NVDA and the screen switched off: order sent at the first try. At 400 percent: one column. The customer was asked, and tried it himself. He found one more thing: the page after the order had the title "Shop", as all the others. Now it is called "Thank you, order received".

## Kept

- axe in CI for five states of the form
- One test: send an empty form, the focus is on the summary
- Checklist for a release: "main task with the keyboard"

## What can be learned

- 96 points, and the order was impossible.
- The worst problem was a component that had been built with much effort. The simple field was better for everybody.
- One repair in the shared component helped 32 forms: this one and 31 others.
- Not tested: VoiceOver on the phone. This stands in the report.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

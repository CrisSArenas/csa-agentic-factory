# Example: "All 214 tests pass"

*Made up.*

## 1. The report

> "Discount codes are ready. 11 new tests, all 214 pass. Can be released."

It is Thursday, 15:30. The newsletter with the code goes out on Friday morning to 60,000 people.

## 2. What shall be seen?

1. In the cart, type `SPRING10`, sum falls by 10%
2. Wrong code: clear text, sum stays
3. In the mail with the confirmation: discount and right sum

Started, test account, cart with two articles: 24.90 and 9.95 = 34.85.

## 3. The way

| Time | Done | Seen |
|---|---|---|
| 0:20 | Cart opened | There is the field "Discount code" |
| 0:35 | `SPRING10`, Enter | **The page goes to the checkout.** Without a discount |
| 0:50 | Back, again, now with a click on "Apply" | 31.37. By hand: 34.85 x 0.9 = 31.365. Good |
| 1:10 | `spring10` in small letters | "Invalid code" |
| 1:25 | `SPRING10 ` with a space at the end (copied from a mail) | "Invalid code" |
| 1:50 | Reloaded | Discount is gone, field empty |
| 2:10 | Double click on "Apply" | 28.23! Twice 10% |
| 3:00 | Paid in test | Mail: sum right, line "Discount: undefined" |

Three minutes. Six faults. Enter, small letters, space, reload, twice, mail.

Console: nothing red. Network: with a double click, two requests, both 200.

## 4. And the 11 tests?

They call `applyDiscount("SPRING10", cart)`. It calculates rightly. Nobody presses Enter in them, nobody copies from a mail. They are good tests, for what they test.

## 5. Other eyes

360 pixels: the button "Apply" lies under the chat bubble. On the phone, one **cannot** use the code at all. 71% of visitors come by phone.

Picture sent to the builder, with the size of the window.

## 6. Repaired, until 17:40

- Enter applies. Input is trimmed and made large
- Discount hangs on the cart, on the server. Once for each code: unique index
- Mail
- Bubble moves up on this page

Same list again: all as expected. Picture of each step into the pull request.

## 7. What becomes a test?

One complete way, as the 12th: on the phone size, code with a space and in small letters, twice clicked, reloaded, paid, mail contains "Discount (SPRING10): -3.48".

34.85 - 31.37 = 3.48. Yes.

The others lower down: trimming and large letters as a test of the logic. Twice as a test with the database.

## 8. Friday

60,000 mails. In the first hour, 1,900 people use the code. In the log: 38% typed it in small letters or with a space. That would have been 722 times "Invalid code" within an hour.

## What to notice

- 214 green tests, and three minutes of clicking.
- Nobody was wrong. Nobody had looked.
- "Copied from a mail" was the thought that counted: where does the code come from?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: seven requests on one morning

*Made up.*

## 1. 9:02 "What does the function `settle()` do?"

Question. Read it, answer in four sentences. No skill.

## 2. 9:10 "The button should say 'Save' and not 'Submit'."

Small, easy to undo. Said: "Changed in one place, tests run, here is a picture." While searching: the word also stands in the Spanish text. Asked, yes, changed too. Six minutes.

## 3. 9:20 "Can you quickly delete old customers? The list is long."

The word "quickly". What happens if it goes wrong? Data are gone. **Not small.**

Said back: "You want customers without an order for five years to disappear from the list in sales. Shall they be deleted, or only hidden?" Answer: "Hidden is enough, of course!"

Path: hide, a field and a filter. Care: normal. The deletion would have taken invoices with it that must be kept for ten years.

## 4. 9:45 "We need an app."

Vague. `interview`. After four questions: the drivers want to see the next address, without calling. They have phones with a browser. So: one page. Then `spec`, half a page.

Without the questions: two stores, six months.

## 5. 10:30 "Snowflake is so expensive."

Platform named. The map: `snowflake-cost`. Only this one opened, and in it only the file with the questions. First number after 15 minutes: one warehouse runs all night.

## 6. 11:05 "Everything is slow since yesterday!"

Fault, hurts now. How many people, which pages? All. `incident`. First question there: what changed yesterday? A release at 17:40. Going back, 11:12. Then, calmly, `debugging`.

Had `performance` been opened first, one would have measured beautifully for an hour, while people waited.

## 7. 11:30 "Three things: export as CSV, a new logo, and somebody says our login is unsafe."

Three paths:

| | Path | Order |
|---|---|---|
| Login | "Who says it, what exactly?" A mail from a stranger, with a screenshot of another customer's data. `security-incident` | **Now** |
| CSV | `spec` with five lines, `build` | Tomorrow |
| Logo | Small | In between |

The most important thing stood in the last half sentence.

## What was opened?

| Request | Skills |
|---|---|
| 1, 2 | None |
| 3 | None. One question |
| 4 | `interview`, `spec` |
| 5 | `snowflake-cost` |
| 6 | `incident`, `debugging` |
| 7 | `security-incident`, later `spec` and `build` |

Seven requests, and never more than one skill open at a time.

## What to notice

- "Quickly" stood at the most dangerous one.
- "We need an app" was a page.
- The size of the work had nothing to do with the care it needed: number 3 was one line of SQL.

## And in the afternoon

One of them came back. The export as CSV had begun as "small". After an hour: 40,000 lines, names with commas, and the customer opens it in a program that turns long numbers into `4.7E+12`. Third surprise, so back to this skill. New path: `spec`, ten lines, with a real file of the customer as a check. Ready the next day, at the first try.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

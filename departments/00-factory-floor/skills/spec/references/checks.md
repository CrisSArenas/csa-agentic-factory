# Checks that one can run

## The form

> **When** [situation] and [action], **then** [what one sees, with a number].

| Vague | Checkable |
|---|---|
| "Uploads work well" | When a photo of 20 MB is uploaded, a message comes within 1 second, and nothing is stored |
| "Is quick" | With 50 people at the same time, the list appears for 95% within 800 ms |
| "Is safe" | When a customer changes the number in the address to one of somebody else, they see "not found" |
| "Good error messages" | When the card is refused, the text says so, and the cart is still full |
| "Works on the phone" | At a width of 360 pixels, everything can be used without moving sideways |
| "Good answers by the AI" | Of the 60 questions in `evals/invoices.json`, at least 54 are right, and none invents a number |

## Where do cases come from?

Go through each input and ask: empty, one, many, too many, wrong kind, twice, at the same time, late, with letters of another language, of somebody else.

And through each thing that you need from others: gone, slow, answers rubbish, answers twice.

Not all of them go into the spec. Take those at which somebody would say: "That may not happen."

## Who can run it?

| | |
|---|---|
| A command | Best. Becomes the `check` of the task on the board |
| A person with steps | "Open page X as customer B. You see ..." |
| A number after the release | "After two weeks, below 30 requests a month at support." With a date, and who looks |

A check that only the builder can judge is none.

## How many?

For a normal feature 6 to 15. Fewer: the wrong cases are missing. More than 20: cut the feature, or put equal ones into a table:

| Role | Own invoice | Invoice of others | Delete |
|---|---|---|---|
| Customer | yes | no | no |
| Support | yes | yes, with a reason | no |
| Accounting | yes | yes | no |
| Not logged in | no | no | no |

Tables for rights find holes that no text shows.

## For things without a surface

| Kind | Check |
|---|---|
| Pipeline | Number and sum equal the source. Second run changes nothing |
| Move | 1,000 requests give the same answer, old and new |
| Speed | Before 2.1 s, after below 0.5 s, measured with the same command |
| Repair | The test that shows the fault is red before, and green after |
| Tidying up | All tests are green, and the public form is unchanged |

## Check the check

Read it aloud to somebody: "How would you find out?" If they begin with "well, one would have to see", it is not ready.

And once: could something **wrong** pass all checks? "Everybody always sees 'not found'" would pass the third line above. So the normal case belongs to it.

## Words with a number

| Instead of | Write |
|---|---|
| Quick | 95% below 800 ms, with 50 people at the same time |
| Always available | Goal for the month, see `slo-design` |
| Large files | Up to 2 GB. Above: message before the upload |
| Many users | 3,000 a day, 120 in the busiest minute |
| Soon | Within 5 minutes, and the page says so |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

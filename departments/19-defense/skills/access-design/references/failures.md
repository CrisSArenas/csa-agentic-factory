# When rights go wrong

| Sign | Cause | How to prove it | Repair |
|---|---|---|---|
| Changing the number in the address shows a foreign record | The record is loaded by its number alone | Two invented users, one request | Owner in the query. Then call `soc-lead`: was it used? |
| The page is right, and the export contains everything | The export has its own query | Export as the second user, count rows | The export uses the same layer |
| A list shows foreign titles, and opening gives 404 | Only the single record is checked | Search for a word that exists only in a foreign record | The same condition in lists and search |
| A user changes their own role | The program saves every field that arrives | Send `"role": "admin"` with the profile | A fixed list of fields that may be changed |
| A file can be opened by anyone with the address | Files are in public storage | Open it in a private window | Signed addresses that end, made after the check |
| Someone who left the team still sees everything | The role is stored in a token that lives for a day | Remove them, and try the old session | Read rights from the database, or short tokens |
| After the change, the right people get 404 | The table forgot a case, such as a deputy | The log of refusals, sorted by person | Add the line to the table, signed, then to the code |
| Rights work, and the page needs 4 seconds | One question to the rights service for each row | Count the questions | Ask once for all rows, or put the condition into the query |
| Customer A sees the data of B, once a week | A connection kept the customer of the request before | Load test with two customers at once | `SET LOCAL` inside the transaction, and a test that runs both at the same time |

## The trap: "the numbers cannot be guessed"

Long random numbers are good, and they are not a right. Numbers appear in links, in emails, in the history of the browser, in logs and in the answers of other functions. Whoever has the number has the record. The check is needed anyway, and with the check the number may even be short.

## The trap: 403 or 404?

"403, not allowed" tells a stranger that the record exists. With a list of numbers they can count your customers. 404 for foreign records, and 403 only for things the person knows about, such as a button of their own team that needs a higher role.

## The trap: testing as administrator

Developers often use an account that may do everything. Then every test is green. Make the **weakest** user the standard in development, and switch to another one only for a reason.

## Finding all places in old code

Search for the ways in, not for the word "permission". List all routes, jobs, exports and file handlers. Beside each one write the line where the owner is checked. Empty lines are your list of work. In an application with 60 routes this takes about half a day, as a rule of thumb.

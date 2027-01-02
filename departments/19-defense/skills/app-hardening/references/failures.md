# When a protection breaks something, or does nothing

| Sign | Cause | How to prove it | Repair |
|---|---|---|---|
| The page is empty after switching on the policy | Inline scripts or a foreign source | The console says "Refused to execute inline script" and names the line | Move the script into a file, or give it the nonce of this answer. Not `unsafe-inline` |
| The policy is on, and the check says it is weak | `unsafe-inline`, `*` or `data:` in `script-src` | `headers_check.py` names the word | Find out which script needs it. Usually one old tool for statistics |
| Visitors cannot reach a subdomain any more | `includeSubDomains`, and one of them has no TLS | The browser says it must use HTTPS | Give it a certificate. Browsers remember the rule, so going back takes as long as `max-age` |
| The nonce is the same in each answer | The page is stored in a cache | Load it twice and compare | Do not store pages with a nonce, or use hashes for fixed scripts |
| A partner gets 400 since yesterday | The stricter schema refuses an extra field | Look at the refused field in the log | Accept this field by name. Do not switch `strict` off |
| Uploads of some phones are refused | A kind of picture you did not know, such as HEIC | Look at the first bytes of the file | Add it to the allowed list, and convert it on the server |
| The form fails for people with two tabs | One token for the whole session was replaced | Open two tabs and send the first | Keep the token for the session, or bind it to the form |
| The error page shows a path of the server | An error inside the error page | Cause an error in the template itself | A fixed page without logic as the last way out |

## The trap: "the framework does that"

It is true for the normal case. Ask for the exceptions: raw queries for reports, the function that marks text as safe, a second interface for the app, a handler for files. Search for these words in the code. In most projects there are between three and ten such places, and they are where the trouble is.

## The trap: a filter in front

A web application firewall in front of the application is useful. It gives time when a hole becomes known, and it stops the noise. But it only knows patterns, and it does not know who may see which invoice. If a repair exists only in the filter, write a task with a date for the real one.

## When something is urgent

A header that breaks the page: go back to "report only", it is one word. An input check that refuses customers: allow the one field. Write down what you opened and until when. "Temporary" without a date is how most holes are made.

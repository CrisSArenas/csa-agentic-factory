# APIs that hurt

## A. Users do it wrong again and again

Then it is not them. Look at the last 50 requests with an error, by code. Which one is at the top? Change the interface, the name, or the error text, and not the documentation.

| They do | Because | Repair |
|---|---|---|
| Send `price: 12.5` | It does not say cents | `price_cents`, and the error says it |
| Forget the second call | One must know it | The first one does both, or the state says "next step" |
| Ask each second | There is no message | Webhook, or `Retry-After` |
| Load everything, and filter at home | Filter is missing | |

## B. Errors that do not help

`{"error": "Bad request"}`. Support has to look it up, each time. Good: which field, which value, what is allowed, number for support. Without secrets, and without the inside.

## C. Customer A sees data of B

Access by id, and only the login was checked. The most frequent hole of all APIs. **Now**: close it, `security-incident`. Then a test for each call with a second account, by machine.

## D. Chatty

42 calls for one page. Give what is needed together in one call, or accept lists (`?ids=`). Look at the trace, and not at the design.

## E. Fat

One call gives 60 fields, 4 levels deep, "because somebody could need it". Slow, dear, and every field is now a promise. Small by default, `?include=items` for more.

## F. Your tables outside

`status: 3`, `cust_fk`, `is_del`. You can no longer change the inside. Put a translation between, for new fields at once, for old ones in three phases.

## G. Twice charged

The network broke off, the customer's program repeated it. Key against doubles, stored together with the result, at least a day. Test: same request twice **at the same moment**.

## H. Slow for one customer

They have 90,000 orders, and the list without an end. Limit on everything, also "small" lists inside of an answer.

## I. Two styles

`created_at` here, `createdAt` there, 400 and 422, pages and marks. One page with rules, a linter (`spectral`), and for old things: leave them, note it, change with the next version.

## J. Documentation lies

Written by hand, and then the code changed. Make it from the code, or the code from it. And run the examples in the documentation as tests.

## K. Agents as users

More and more callers are AI agents. They read the description literally, and try. So: clear descriptions **when** to use it, errors that say what to do, no dangerous call without a second step, limits for each key.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

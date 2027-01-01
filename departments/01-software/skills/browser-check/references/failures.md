# You see something strange

| Sign | Look at |
|---|---|
| White page | Console, first red line. Mostly an exception while drawing |
| White only after reloading or by direct address | The server does not know this address. Setting for programs in one page |
| Button does nothing | Console. Something transparent lies over it? It is disabled, and does not look like it |
| Works at the second click | The first one only took away the focus. Or the code came late |
| Old version | Cache, service worker. Private window |
| Twice in the list | Double click, or sent twice |
| `undefined`, `NaN`, `[object Object]` | A field is missing in the answer. Network |
| Date one day off | Time zone |
| 401 after some time | Session has ended, and nobody refreshes it |
| CORS error | Mostly the server answered with an error, and without the headers. Look at **its** log |
| Different from the design | Real data, long texts |
| Only in Safari | Dates, `dvh`, missing function, cookies of others |
| Jumps | Pictures without size, font comes later |

## Is it mine?

Same steps on the state before the change (`git stash`, or the version in production). Was it there too? Then write it down, and do not repair it on the way.

## Looking did not help

- **Looked at the wrong thing.** Is this your version? Put a word in on purpose: does it appear?
- **Picture taken, and not looked at.** An agent reports "screenshot saved". What is on it?
- **Too clean.** One user, three articles. Load 1,000.
- **Logged in as administrator.** They may do everything. Take a normal one.

## Somebody reports a fault, and you do not see it

Ask for: address, time, browser and size, what was clicked before, picture of the **whole** window. Then the same account kind, same size, same language. Log of the server at this minute. Often the difference is: extension, zoom, company network, old tab since Monday.

## The agent has no eyes

It can read the structure of the page, and not see that the text is white on white. So pictures for looks, and a person for the last look at important pages. And the other way round: the structure shows things that one does not see: missing names, wrong order.

## Production

Only with a yes, test account, nothing that sends or pays. Is a test order needed? Agreed with those who pack it, and a name that everybody knows: "TEST - do not send".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Getting around it

You are now somebody who has read the repair. An hour, at least ten attempts, from different lines.

| Direction | Attempts |
|---|---|
| **Other door** | Old interface (`/v1`), app interface, GraphQL, export, mail link, administration, import, job, webhook |
| **Other method** | `GET` -> `POST`, `HEAD`, several at once in one request |
| **Other form** | Large letters, encoded once and twice, `/./`, backslash, zero byte, other alphabet, spaces at the end |
| **Other kind** | List instead of text (`id[]=7`), object, number as text, empty, twice the same field |
| **Other user** | Logged out, other company, blocked, just deleted, share link |
| **Other time** | Two at once, between checking and using, after expiry |
| **Other order** | Step 3 without step 2 |
| **Indirectly** | Stored first, used later. Name of the file, text in a mail, number in the search |
| **Inside** | Another service calls without a check, "because it is internal" |
| **Around it** | Cache has still the old answer. Server directly, past the guard in front |

## Typical half repairs

| Repair | Passed by |
|---|---|
| `if ".." in path` | Encoded, absolute path, link |
| Removes `<script>` | `<img onerror=...>`, nested |
| Checks the host by `startsWith` | `https://good.example.evil.example` |
| Checks the address, then asks for it | Name leads somewhere else the second time. Redirect |
| Right checked in the page | Interface directly |
| Check in one controller | The other three |
| Random id instead of a check | Ids appear in lists, mails, logs |
| Limit for each IP address | Many addresses. Or a whole office is locked |
| "Internal" header | Can be sent by everybody, if nothing in front removes it |

What holds: resolved and then compared, allowed instead of forbidden, parameters instead of escaping, check at the **data**, guaranteed by the database.

## Writing down

```
1 /api/v1/invoices/7/pdf         404
2 /api/invoices/7/PDF            404
3 /api/invoices?id=7&format=pdf  200  <- went through: list with export
...
```

Went through? Then it was not one hole, but the **cause** is at the wrong place. Back to step 1, and not a third check at a third door.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

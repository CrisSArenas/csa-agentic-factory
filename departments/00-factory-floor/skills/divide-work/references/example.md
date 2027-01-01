# Example: five agents, and why it became three

*Made up. The arithmetic is real.*

## 1. The wish

"Customers can upload documents, they are checked, and support sees them. Take five agents, then we have it tonight."

## 2. Tasks with files, after 20 minutes of looking

| | Task | Files |
|---|---|---|
| A | Upload, server | `src/documents/**`, `src/routes.ts`, migration |
| B | Check for viruses and kind | `src/documents/check.ts`, `worker/**` |
| C | Page for customers | `web/account/**`, `web/i18n/en.json`, `es.json` |
| D | Page for support | `web/support/**`, `web/i18n/en.json`, `es.json` |
| E | Mail when refused | `src/mail/**`, `src/documents/check.ts` |

Seams:

- A and B: same folder. B and E: the same **file**
- C and D: both need the translations
- C, D need the answer of A
- All: what states can a document have?

## 3. Chains

```
states and form -> A -> C
                -> B -> E
                -> D
```

E is 15 lines at the end of B. An own agent for it: brief, reading, check, joining = 30 minutes for 15 lines. So E goes to B.

A and B in one folder: A gets `documents/store.ts` and `routes.ts`, B gets `documents/check.ts` and `worker/`. They meet in one function: `onStored(documentId)`.

C and D: each one writes translations into an **own** file: `i18n/documents.customer.*`, `i18n/documents.support.*`. Two lines so that both are read: done before, by the manager.

Left: A, B+E, C+D? Or C and D apart? Both pages use the same list with states. One agent builds the list, and uses it twice. So three.

## 4. The agreement, 25 minutes

```
state:  "checking" | "accepted" | "refused"
reason: only for refused: "virus" | "kind" | "size"
max 20 MB, pdf jpg png. Kind is taken from the CONTENT, and not from the name
GET /api/documents        -> own ones. Support: ?customer=ID
Download only for "accepted". For support too.
Somebody else's: 404
```

Three filled examples.

When trying it with the example "refused": what does support see, if it was a virus? The name of the file, no download. Who has that? Nobody. Went to C+D.

## 5. Two first

A and C+D begin at 14:00. At 14:40 a question from C+D on the board: "Time of upload is missing in the answer. We want to sort." True. Agreement: `uploadedAt` added, both told, line in the log. B had not begun yet, and got the new one at once.

With five agents beginning at the same time, this would have been five changes.

## 6. Joining

| Time | |
|---|---|
| 15:20 | A joined. All tests, one upload by hand |
| 15:50 | B+E joined. Test virus file (the harmless EICAR text): refused, mail comes |
| 16:10 | C+D joined. Red: translations in Spanish, two keys missing. 5 minutes |
| 16:30 | Security review: high risk, because of uploads from strangers. Find: `image.png` with HTML inside was delivered as HTML. Content type fixed, `nosniff`. 20 minutes |
| 17:05 | Ready |

## 7. Counted

| | Three | Estimated for five | One alone |
|---|---|---|---|
| Until ready | 3 h 25 | 4 h, with collisions | 6 h |
| Time of the person | 55 min | 2 h | 25 min |
| Use of tokens | 3.1 x | 6 x | 1 x |

"But with five it would be quicker!" In the old way of cutting, B and E would have changed the same file, and C and D the same translations. Two collisions were certain.

## What to notice

- 45 minutes of looking and agreeing, before the first line.
- The smallest task (E) was no task.
- Trying the agreement with "refused" found a part that nobody had.
- Starting two first made a change cost five minutes, instead of an hour.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

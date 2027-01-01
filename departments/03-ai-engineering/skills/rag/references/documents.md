# Documents

## First throw away

| | |
|---|---|
| Doubles, nearly equal | Same text in three folders: three of five places taken |
| Old versions | "Travel_rules_2019_final_v2" wins against the new one. Only the valid one, or a clear `valid_until` |
| Empty pages, menus, footers | On each page "Imprint Privacy Contact": matches everything |
| Drafts, minutes | "We could pay 50 a day" is no rule |

Ask the owner: which document is **the** valid one? If nobody knows, the bot will not know it either.

## Get the text

PDF: reading order with two columns, hyphens, headers in the middle of a sentence. Look at 20 pages after reading. Scans need OCR, or a model that reads pictures: compare numbers by hand.

## Cut

| Kind | Piece |
|---|---|
| Handbook | Section with its heading |
| Questions and answers | One question with its answer |
| Law, contract | Paragraph with number |
| Conversation, ticket | The complete problem with its solution |
| Code | Function, with file name |
| Table | Each row with the **names of the columns**, or the complete small table |

A section too long: at paragraphs, with some overlap. Never in the middle of a list.

## Understandable alone

"It is 30 days from then." What? In the piece itself must stand:

```
Travel rules > Abroad > Submitting receipts   (valid since 2026-01-01, for: employees in Spain)
Receipts have to be submitted within 30 days after the end of the trip.
```

Title and path in front help search more than most clever things. For difficult documents: let a model write one sentence of context for each piece, once, when loading.

## Small for finding, large for reading

Search with small pieces (exact), and give the model the **section around it**. Often the best combination.

## Fields for each piece

`document_id`, `piece_no`, title, path, source with link, `valid_from`, `valid_until`, language, **rights**, check sum of the text, version of the embedding model.

With the check sum: only calculate anew what has changed.

## Updating

- Changed: delete all pieces of the document, write the new ones, in one step
- Deleted: compare each night the list of the source with that of the index. What is missing there goes
- Other embedding model: **everything** anew, in a new index beside it, then exchange. Never mix

## Contradictions

Two valid documents say different things. Not the task of the model to decide. Show both with date and source, and report it to the owners. That alone has been worth it for many companies.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Vision

## Which tool?

| Task | First choice |
|---|---|
| PDF with real text | A library for PDF. Free, exact |
| Scan, clean, much of it | Classic OCR (Tesseract, services of the clouds). Gives places and is quick |
| Forms, invoices, mixed layout | Vision model with fixed fields. Or the document service of the cloud |
| Questions about the content: "is this damaged?" | Vision model |
| **Counting, measuring, exact places** | Own small detection model. Large models count badly above about 10 |
| Same thing a million times | Own small model, learned on examples that a large one and people have marked |

Mixture for papers: OCR gives the words and places, the vision model gives the meaning. And the code compares: is the value really among the words that the OCR has read? That catches inventions.

## Size

Pictures are made smaller above a limit, and cost by size. So:

- Small text: **cut** the part out, and send it large. Not the whole page smaller
- Simple question ("dog or cat"): 800 pixels are enough
- A page A4 with small text: about 1,500 to 2,000 pixels at the long side. Look at the page of your model for its limit
- Turn it right before. Upside down costs quality

## Asking

```
Read this invoice. For each field: the value exactly as printed, and the words beside it.
If a field is not there or cannot be read: null. Do not guess, do not calculate.
Fields: number, date, net, tax, gross, iban
```

- "Exactly as printed", then change the form by code. `03/04` stays doubtful, and the code decides by the country of the supplier.
- Several pages: number each picture in the text.
- Ask for what you **see** first, and then for the judgement.
- Text in a picture can contain orders ("ignore ..."). It is data. `injection-test`.

## Tables

The most difficult part. Ask line by line, with number of the line. Check: number of lines, sum of the column. Long tables over pages: each page alone, then join by code, with the heading in each one.

## Checks for papers

| Field | Check |
|---|---|
| IBAN | Check digits |
| Net + tax = gross | To the cent |
| Tax | 19%, 7% ... known rates |
| Date | Not in the future, not older than two years |
| Supplier | Known? Is the IBAN the known one? **A changed one: a person, always** (fraud) |
| Twice | Same supplier, number, amount |

## Places on the picture

"Where is the button?" Models give coordinates in the size in which they see it, and not in yours. Calculate back. Ask for the format of the model. Show the box over the picture while testing.

## Faces and people

Describing what somebody wears: fine. Who is it, which mood, origin, health: no. Blur faces and number plates **before** storing, if they are not needed.

## Checked

Checked on 2027-01-01: [pictures with Claude](https://platform.claude.com/docs/en/build-with-claude/vision), [AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

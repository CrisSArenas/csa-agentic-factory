# Spec: invoice download

**Goal:** Customers download their own invoices as PDF without writing to support.

**Users:** Account owner, billing role and accountant role of a company.

## What they can do

1. As an accountant, I can download each invoice from the billing page, so that I can do the books.

## Checks

| # | When | Then |
|---|---|---|
| 1 | The accountant clicks "Download" | The PDF with that invoice number is saved |
| 2 | A company has no invoices | The page says when the first one will come |
| 3 | The storage does not answer within 5 seconds | A message appears, with a way to try again |
| 4 | A normal team member opens the address | 403, and no file name is shown |
| 5 | A user of another company opens the address | 404, the same as for an invoice that does not exist |
| 6 | Someone logged out opens the address | The login page |

## Limits

- The download starts within 2 seconds for files up to 5 MB.
- Every download is logged with user, invoice and time.

## Not included

- All invoices in one file
- Sending invoices by email

## Risks and open questions

| Question | Who decides | Answer |
|---|---|---|
| Can an accountant see invoices from before they joined? | Owner | Yes |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

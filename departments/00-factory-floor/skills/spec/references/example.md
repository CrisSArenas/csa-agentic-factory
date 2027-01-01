# Example: invoices for customers

*Made up. The arithmetic is real.*

## The spec

```
# Customers download their invoices

Goal      Customers get their invoices without asking support.
Why       140 requests a month, 6 minutes each = 14 hours.
Users     Customers with a login. Support sees the same page.

What they can do
  1. In "My orders", each order with an invoice has the button "Invoice (PDF)".
  2. A click downloads the file. Name: invoice-2026-00417.pdf

Checks
  C1  When order 417 (invoice exists) is opened, the PDF downloads within 3 s,
      and number and sum equal those in accounting.
  C2  When the invoice does not exist yet, there is the text "Ready on the next
      working day", and no button.
  C3  When somebody opens /invoices/418 of ANOTHER customer: "not found" (404, not 403),
      and one line in the audit log.
  C4  When nobody is logged in: login page, then back to this order.
  C5  When the storage does not answer: after 3 s "Please try again in a moment", with a button.
  C6  When an invoice was cancelled: the button says "Cancellation (PDF)".
  C7  With keyboard and screen reader, the button can be reached and is named with the number.
  C8  Four weeks after the release: below 30 requests a month. Looked at by: Ines, on 2 June.

Limits        Invoices contain addresses: no public addresses for files, link valid for 60 s.
Not included  Invoices before 2024. Sending by mail. All of a year at once. New layout.
Must not change  The nightly export for the tax advisor reads the same folder.
Assumptions   Accounting writes the file under the number of the order.
Open          How are invoices stored that have two orders? -> Ines asks accounting, until Tuesday.
```

One page.

## What it prevented

**C3.** The builder had planned 403 ("not allowed"). That tells a stranger: this invoice exists. With 418, 419, 420 ... one could count how many invoices the company writes. In the review, C3 was tried with `curl`: at first the PDF **came**. The button was hidden, and the door was open. Repaired in 20 minutes. Without this line, somebody else would have found it.

**The open question.** Answer of accounting on Monday: "Two orders, one invoice? About 9% of all. The file has the number of the first one." So the assumption was wrong. Without the question: for 9% "not found", and they call support. 140 x 0.09 would have remained, plus angry people.

**Not included.** On day 3, sales asked: "All invoices of a year as a ZIP, that is only a small thing?" It stands there. New task, next month. In the end, nobody ordered it.

**C6.** Came from the question to support: "What is strange about invoices?" Cancellations. Two a week.

## What happened with C8?

On 2 June: 51 requests in the month. Not below 30! Why? 33 of them: "I need the invoice of 2023." That was under "not included", with the guess that hardly anybody asks for it.

The number made it visible. Invoices of 2023 came two weeks later. In July: 17.

```
saved: (140 - 17) x 6 min = 12.3 hours a month
```

## For agents

The same spec went to two agents, one for the server, one for the page. In addition:

```
May change:   src/invoices/**, src/pages/orders/**, tests for both
May not:      src/auth/**, jobs/export_tax/**
Proof:        npm test invoices && npm run e2e -- invoices
In doubt:     stop, write the question onto the board
```

One stopped: "C6: where do I see that an invoice was cancelled?" A good question. Two minutes. If it had guessed, we would have noticed it at the tax advisor.

## What to notice

- The most expensive line was eight words about other customers.
- One open question with a name and a date was worth more than three pages.
- The check after four weeks showed a wrong decision, and not a fault of the builder.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

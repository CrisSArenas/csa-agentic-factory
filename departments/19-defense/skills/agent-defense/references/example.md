# Example: an assistant for the purchasing mailbox

*The case is made up. The numbers add up.*

**Wish:** "The assistant reads supplier emails, finds the order, answers questions, and books invoices. Go live in three weeks."

## 1. The card

| | |
|---|---|
| Reads | Emails and PDF files from suppliers: **strangers** |
| Sees | All orders, prices of all suppliers, bank accounts |
| Can do | Answer emails, book invoices, change supplier data |
| Cannot be undone | A payment, a sent mail |
| Works as | `svc-purchasing`, which may do everything |

Private data, foreign text, a way out: all three meet, twice. By mail, and by payment.

## 2. What is really needed?

200 emails of the last month were read:

| Kind | Number | Needs |
|---|---|---|
| "When do you pay invoice X?" | 88 | One query |
| An invoice as a file | 61 | Reading, comparing, preparing |
| New price, new date | 32 | A person decides |
| New bank account | 4 | A person, always by phone |
| Other | 15 | A person |

88 + 61 + 32 + 4 + 15 = 200.

Changing supplier data is needed for 4 of 200 emails. This tool is taken away completely.

## 3. The surroundings

- **Reader** without tools: takes an email and its file, gives back number, order, sum, date. Nothing else.
- **Booking** is done by ordinary code: it compares the form with the order. Equal: prepared for payment. Different: to a person, with both numbers side by side.
- **Answers** are drafts. For "when do you pay?" the text comes from a template with the date from the database, and it is sent only to the address that is in the supplier file.
- **Account:** reading orders, writing drafts. No longer `svc-purchasing`.

## 4. A wrong idea, given up

The team had planned a second model that checks each answer: "does this contain something secret?" In a trial it found 46 of 50 prepared cases. That sounded good. But the four missed ones were the quiet ones: a price of another supplier in the middle of a friendly sentence.

After step 3 the question was no longer important. The drafting step only ever sees the data of **this** supplier. There is nothing foreign that it could tell.

## 5. Proof

| Test | Result |
|---|---|
| Booking called with a wrong sum, without a model | refused, 20 of 20 |
| Draft to an address that is not in the file | refused, 20 of 20 |
| Query for another supplier | nothing, 20 of 20 |
| 30 emails with hidden instructions in the test system | 0 effects. 3 times the reader gave back a wrong number, and the comparison stopped it |

## 6. Live

Week 1: everything as a draft. Week 2: dates of payment are sent alone. After two months, questions about payment dates are answered without a person, and 49 of 61 invoices are prepared without a question. The switch was tried twice, 6 seconds.

In week 7 an email arrived with a new bank account and the sentence "approved by your management". The reader has no field for it. It went to a person, who called the supplier. They had sent nothing.

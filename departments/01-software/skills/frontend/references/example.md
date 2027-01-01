# Example: a form with 23 fields

*Made up. The arithmetic is real.*

## 1. The complaint

> "People don't register their bicycles with us. The page needs a better design."

An insurance for bicycles. 1,000 visitors a month begin with the form, 190 finish it. 19%.

## 2. Look, before drawing

Numbers by field: where do they leave?

| Field | Leave here |
|---|---|
| 1 to 6: name, address | 4% |
| 7: frame number | **41%** |
| 8 to 16: brand, type, color, year, price, receipt ... | 22% |
| 17 to 23: bank, birthday, "how did you hear of us" | 14% |

Watched three people. All at field 7: "Frame number? Where is that?" One goes into the cellar. Two close the page.

So it is no matter of design. It is: they must stand up.

## 3. For what one thing?

"Somebody has just bought a bicycle, sits on the sofa, and wants to have it insured **before** they sleep."

## 4. What is needed tonight?

Asked the insurance, field by field: "What happens if this is missing?"

| Needed for the contract | Later | Never |
|---|---|---|
| Name, birthday, address, price of the bicycle, bank | Frame number (within 14 days), receipt (photo, when something happens) | Color, type, brand, year, how did you hear, telephone, title, ... |
| 7 | 2 | 14 |

14 fields: nobody knew what for. "It has always been like this."

## 5. Words and order

```
Insure your bicycle
Takes 2 minutes. Starts tonight.

What did it cost?            [  1,200 ] €        -> at once: "7.80 € a month"
Your name                    [            ]
Date of birth                [ 14.03.1988 ]      "We need it for the contract"
Street, number               [            ]      (address suggests itself after 3 letters)
Account (IBAN)               [            ]      "First payment on 1 June"

[ Insure for 7.80 € a month ]
You can cancel each month.
```

The price **first**: one sees what one gets. In the button: what happens, and what it costs.

Afterwards: "You are insured since today, 21:40. One thing is missing: the frame number. It stands under the pedals, turn the bicycle over. [Picture] [Enter now] [Remind me tomorrow]".

## 6. States

- IBAN wrong: check digits at leaving: "One digit is wrong. Please compare". Spaces are allowed
- Price 0 or 50,000: "Above 8,000 please call us: ...". The number, and not "invalid value"
- Payment service does not answer: "You are insured. The account will be checked tomorrow, we will write to you"
- Went back: everything still there
- Already a customer: recognized by mail? That would tell strangers who is a customer. So only after sending, by mail

## 7. Looks

The colors and letters of the insurance. One column, 24 distance, one green button. Picture: **a real one**, of a bicycle in front of a real front door, by a colleague. No shield, no family that laughs.

Tried: 360 pixels, thumb. Keyboard for numbers at price and birthday. Tab through everything. Screen reader reads the price when it changes (`aria-live`).

## 8. After two months

| | Before | After |
|---|---|---|
| Fields | 23 | 7 |
| Finish | 19% | 58% |
| Time | 9 min | 1 min 50 |
| Frame number comes within 14 days | | 81% |
| The rest | | Reminder, then a letter. 6% never. The insurance can live with that |

190 contracts a month became 580.

The head of marketing missed "how did you hear of us". Now it stands on the page **afterwards**, one click, 44% answer. More than before.

## What to notice

- "Better design" was: ask for less.
- 41% in one field. Without numbers by field, one would have painted beautifully.
- The question "what happens if this is missing?" deleted 14 fields.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

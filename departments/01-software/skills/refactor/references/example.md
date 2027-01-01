# Example: nine places for one kind of payment

*Made up. The arithmetic is real.*

## 1. The reason

Shop, six years old. Kinds of payment: card, invoice, PayPal. Wanted: direct debit. Estimated: 9 days. "Why so long?" Because the kind stands in nine places:

```
$ grep -rn "'paypal'" src | wc -l
31    in 9 files
```

Fees, texts, refund, export for accounting, mails ... everywhere `if (kind === 'card') ... else if ...`. The last new kind (PayPal) had forgotten one place: refunds went into nowhere for three weeks.

**Sentence:** "Afterwards, a new kind of payment is one file, and the compiler says what is missing in it."

## 2. Net

Tests: 22. Turned three lines: one turned red, two did not. So first: 60 real orders (without names), each through fees, text, refund, export. Results stored: 240 values. Two hours. This net found everything later.

## 3. Goal on paper

```ts
type PaymentKind = {
  label: Record<Lang, string>;
  fee(amountCents: number): number;
  refund(payment: Payment): Promise<RefundResult>;
  accountCode: string;
  ...
};
const kinds: Record<Kind, PaymentKind> = { card, invoice, paypal };
```

Not: classes, a factory, plugins from outside.

## 4. Steps

| # | | Minutes | Green |
|---|---|---|---|
| 1 | `kinds` with only `label`. First of the 9 files uses it | 10 | Yes |
| 2 to 4 | `label` in the three other places, old `if` away | 20 | Yes |
| 5 | `fee` | 15 | **No.** PayPal in the export had 2.9%, in the checkout 3.4% |

Stop. Which one is right? Not decided here: both values stay, as they are (`fee`, `exportFee`), with a comment and a question to accounting. Green. Go on.

| 6 to 11 | `refund`, `accountCode`, texts in mails ... | 90 | Yes, each one |
| 12 | `switch` in the report: has a case `'cash'`. Does that exist? | 15 | |

Query: 0 orders with cash since 2021. Asked: a trial of back then. Deleted, as an own commit.

| 13 | Old helpers away. `grep "=== 'paypal'"`: 0 | 10 | Yes |

13 steps, 13 commits, a day and a half. Merged in four portions, each reviewed on the same day.

## 5. Same as before?

240 values: 240 equal. Tests: none changed. Lines: 1,310 -> 890.

## 6. Now the reason

Direct debit: one file, 74 lines. The compiler: "Property 'refund' is missing". Exactly this one had been forgotten the last time.

| | Estimated before | Now |
|---|---|---|
| Direct debit | 9 days | 1.5 days |
| Tidying up | | 1.7 days (net included) |
| Places | 9 | 1 |

Together 3.2 instead of 9. And in autumn came the next kind: half a day.

## 7. The answer of accounting

"3.4% since 2024. And the export still says 2.9?" For two years, 0.5% too little had been booked as costs: on 1.9 million turnover with PayPal = 9,500. Own change, with their yes, with a date from which on it holds.

If we had "corrected it on the way": a wrong number in the net, a discussion in the review, and nobody would have asked accounting about the past.

## What to notice

- The net came before the first step, and it was made of real orders.
- Two different fees were left standing, written down, and asked.
- The reason came right afterwards, and proved the sentence.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: the release that did nothing

*Made up. The arithmetic is real.*

## 1. The complaint

> "We have repaired the mistake with the VAT, three releases, and customers still get wrong invoices. Cloud Run is broken."

The pipeline is green. In the console: three new revisions, all with a green mark.

## 2. Project, and state

```
$ gcloud run services describe invoices --project=shop-prod --region=europe-west3 --format='yaml(status...)'
latestCreatedRevisionName: invoices-00058-qek
latestReadyRevisionName:   invoices-00058-qek
traffic:
- revisionName: invoices-00054-daz
  percent: 100
```

There it is. 58 is ready, and **100% go to 54**. The traffic is fixed. Each release makes a new revision, and nobody is sent there.

## 3. Who, when, why?

```
$ gcloud logging read 'protoPayload.resourceName:"services/invoices" AND logName:"activity"' --freshness=14d ...
2026-04-28T21:14  anna@corp.example    ReplaceService
2026-04-28T20:52  deploy@shop-prod...  ReplaceService
```

28 April, 21:14: after a bad release, Anna went back to 54. Quite right, in two minutes, at night. The next day she was ill. Nobody knew that traffic stays fixed after going back.

## 4. What does that mean?

Since 28 April, 21:14 until today, 4 May, 11:00: 5 days, 13 h 46 min. In this time:

| | |
|---|---|
| Releases that did nothing | 4 |
| Of these, repairs for VAT | 3 |
| Invoices in this time | 6,412 |
| With the wrong VAT (only a special kind of customers) | 388 |

How counted: with a question to the database, by kind of customer and date, and not by estimate.

## 5. Careful with the repair

The quick hand wants to send 100% to 58 at once. But 58 contains **four** releases that no customer has ever seen. They are all untested in real life, and the bad one of 28 April was 55.

| Step | Share to 58 | Watched | Result |
|---|---|---|---|
| 11:20 | 0%, with an own address (tag) | 10 invoices by hand | right |
| 11:35 | 10% | 2 hours, 21 invoices | right, no errors |
| 13:35 | 50% | An hour, 52 invoices | right |
| 14:35 | `--to-latest` | The afternoon | right |

`--to-latest`, and **not** 100% to 58. Otherwise, the next release does nothing again.

And was the mistake of 55 repaired? Yes, in 56. Looked up, and not believed.

## 6. The 388 invoices

Not a question for IT alone. Accounting decides: corrected ones with a letter. The list went there with number, customer, difference. Sum of the differences: 2,930.

## 7. So that it does not come back

| | |
|---|---|
| The pipeline asks at its end: is traffic at the new revision? If not: red, with the name of who fixed it | The most important |
| A metric, alarm after 12 hours: "traffic fixed" | For nights like this one |
| The page for going back has now a second part: "**and the next morning**" | Free |
| Each invoice carries the revision that made it | Would have shown it in a minute |

The next test of the pipeline: fixed on purpose. It was red, as wanted.

## What to notice

- "Green" meant: the revision starts. Not: customers see it.
- The going back was done right. Only its end was missing.
- After five days, the repair was a risk too, and went in four steps.
- Anna was not the cause. A step that only lives in one head is the cause.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

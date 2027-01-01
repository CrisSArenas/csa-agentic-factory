# Release

## Order

1. Repair and proof in private: closed branch, private advisory. Not in the public collection of tickets
2. Live systems of your own first
3. New version with a neutral text: "Stricter check when loading invoices"
4. At the same time the notice: which versions, how bad, what to do
5. Details and test later, mostly 2 to 4 weeks, or when most have updated

In open source, everybody reads the commits. Between commit and version there should be minutes or hours, and no days. Count on somebody finding the hole from the difference.

## Notice

```
Versions 3.2.0 to 3.4.6: signed in users could read invoices of other customers.
Repaired in 3.4.7 and 3.3.12. Please update today.
Cannot update? Switch off the PDF download: INVOICE_PDF=off
Did it happen to you? In the access log: requests to /invoices/*/pdf with more than N different numbers from one account.
Thanks to ... for the report.
```

What, who, what to do, until then, how to recognize it. No "we take security very seriously".

CVE: GitHub can give one for advisories of a repository. Severity honestly.

## Own customers, if data were hit

Law, times, wording: not by you alone. `security-incident`, `data-privacy`.

## Older versions

Which ones do you still care for? Repair there too, by an own test run: code is different there. Otherwise say clearly: "3.1 and older get no repair".

## Afterwards

| | |
|---|---|
| Sessions, tokens, keys that could have been read | Invalid, new |
| Caches with old answers | Emptied |
| Data that were changed | Found, asked, corrected |
| Alarm for this pattern | For some weeks, see who tries it |
| The one who reported | Thanks, state, name if wanted |

## Learn

Why did nobody notice it? Is there a place at which this **kind** becomes impossible: query always with owner, a library, a check in the pipeline? One of these is worth more than five repaired places.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

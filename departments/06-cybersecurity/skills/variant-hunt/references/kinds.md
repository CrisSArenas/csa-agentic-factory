# Families of mistakes

Starting points for widening. Left: what you have found. Right: where its relatives live.

| Found | Look also at |
|---|---|
| Owner not checked when reading | Changing, deleting, export, list with ids, search, count, attachments, history, comments below it |
| SQL put together from text | `ORDER BY`, names of tables, `LIKE`, reports, raw queries in the ORM, stored procedures |
| Path from outside | Unpacking archives, names of uploads, templates, logs, download by name, language files |
| Command from outside | Pictures, PDF, git, mail programs, cron, file names |
| Request to an address from outside | Webhooks, previews, import "by URL", pictures, PDF from HTML, login by others |
| Script in a page | Mails, PDF, administration, error pages, names of files, Markdown, `title` |
| Missing `await`, answer ignored | All functions that check something and give back a promise |
| Two at once | Everything of the kind "look, then do": stock, vouchers, number given, files |
| Rounding, cents | Discount, tax, splitting, refund, export |
| Time zone | Reports, deadlines, birthdays, jobs at midnight, clock change |
| Error is swallowed | `catch {}`, `except: pass`, `\|\| true`, `ON ERROR RESUME` |
| Limit is missing | Lists, uploads, attempts, mails, searching, unpacking |
| Default value dangerous | All who call without this parameter |
| Secret in the log | Errors, traces, audit, external services |
| Comparison with a wrong type | `==`, text and number, empty and zero |
| Old interface forgotten | `/v1`, mobile, partner, internal |
| Right only in the surface | Each other button that is hidden |

## The wrong idea

Behind it stands mostly a belief. Ask the one who wrote it, kindly:

| Belief | Leads to |
|---|---|
| "Internal is safe" | Services without a check |
| "The framework does it" | Not in raw queries, not in mails |
| "Nobody knows the id" | Random number as the only protection |
| "It comes from our own database" | Stored there by a stranger |
| "The page checks it" | |
| "That happens one after the other" | |

Whoever finds the belief searches by it, and finds places that look completely different.

## Same family, other house

Other repositories, templates from which new services are made (**the template first**), examples in the wiki, generated code, rule files for agents: if the template has the mistake, it will be there again tomorrow.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

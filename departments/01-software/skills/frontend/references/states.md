# States, and what stands there

## Empty

| Case | Good |
|---|---|
| First time | "No invoices yet. The first one appears here as soon as you close an order." + button "Create order" |
| Nothing found | "Nothing for 'shos'. Did you mean 'shoes'?" + "Clear search" |
| All done | "Everything done. Next deliveries tomorrow at 8:00." |

Never: an empty white page, or "No data".

## Loading

Below 0.3 s: nothing. Until 1 s: button shows that it works. Above: the form of the content in gray, at the **same height**. Above 10 s: say how long, and let people go on with something else. And it must end: after N seconds "That takes unusually long", with "Try again".

## Error

Three parts: what happened, what about my work, what can I do.

| Bad | Good |
|---|---|
| "Something went wrong" | "The photo could not be sent. It is saved on your phone. [Try again]" |
| "Invalid input" | "The postcode has 5 digits. You have typed 4" |
| "Error 500" | "We cannot reach the payment service. You were **not** charged. Please try in a few minutes. Number for support: r_82h" |
| "Access denied" | "Only the manager of this group can see it. That is Ana Ruiz. [Ask her]" |

No blame ("You have ..."), no jokes, if somebody has just lost something.

## Done

Say it, where the eyes are. "Sent to ana@..." with "Undo". If the thing disappears from the list: show where it went.

## Too much, too long

A name with 60 letters. 1,000 lines. A number with 9 digits. Text without spaces. A picture 1 to 10. Test it with real monsters from the database.

## In between

- Pressed, and no answer yet: button shows it, cannot be pressed again
- Changed, and not saved: ask before leaving. Better: save by itself
- Somebody else has changed it meanwhile: show both, let them choose
- Offline: one can still read, writing waits
- Session has ended: login, and then **back** to the same place, with what was typed

## No right

Hide what nobody here will ever need. Show in gray, with a reason, what one could get: "Only in the plan Team".

## Dangerous

"Delete 3 invoices? They are gone for everybody, also for Ana." Button: "Delete 3 invoices", and not "OK". For really bad things, type the name. For everything else, "Undo" instead of a question.

## Words

Short. Words that **they** use. Name one thing always the same. Times as people say them: "2 hours ago", and the exact one when asking for it. No "please" in each sentence, no exclamation marks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

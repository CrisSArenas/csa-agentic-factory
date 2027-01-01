# How logins are got around, and what closes it

For defenders: each line is a trial for your **own** test account, with permission.

| Way | How it looks in the log | What closes it |
|---|---|---|
| False page in the middle passes everything on, and keeps the session | Login from an unusual network, right second factor. Then the session from another place | Passkey. Managed device |
| Code typed into the real page ("device code") | Kind of login: device code | Forbid it |
| Many questions on the phone until somebody says yes | 10 or more pushes, then success | Number in the push, limit, passkey |
| Program on the laptop steals the cookies of the browser | No login at all. Session suddenly elsewhere | Binding to the device, short life, EDR |
| Call to the help desk: "I have a new phone" | Reset, new factor, login from a new place | Rule for resets |
| New factor is registered with a stolen session | Registration minutes after a strange login | Registration only from a known device |
| App asks for consent | Consent | Only by request |
| Old protocol | Kind of client: IMAP, SMTP | Off |
| One password for many accounts | Many accounts, few tries each | Passkey, block lists, limits |
| Employee of a supplier | Guest or partner from a new place | Same rules for guests |
| SIM taken over | Reset by SMS | No SMS |

## Locked out by your own rule

1. Emergency account, without this rule. Where is its key?
2. None? Support of the provider, with documents. Days
3. So always: report mode for a week, who would be hit? Then a group of 10. A second administrator logged in beside you

## Typical gaps in reviews

- Exceptions for "service accounts", and three of them are people.
- "Trusted location" = office address. And the guest Wi-Fi goes out with the same one.
- Rule applies to "all cloud apps", except for registering factors.
- Administrators are protected, and the **group** that may change their passwords is not.
- Apps with the right to read and write the directory, secret from 2021, owner has left.
- Two login services since a merger. The weaker one is trusted by the stronger one.

## Leaving

Account closed, and still working: sessions on the phone, personal API keys, shared passwords, programs with an own login, a private mail address at a supplier's portal, flows that run in their name. List for each system, and one trial each quarter with a real leaver (with the personnel department).

## Numbers that lie

"98% have MFA." The 2% are 14 people, among them the head of finance and `scanner@`. Always look at the rest **by name**.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: from the incident to the rule, and back

*Made up. The arithmetic is real.*

## 1. After the incident

An attacker had given consent to an app, "Backup Pro", that read all mailboxes for 11 days. Nobody saw it. Task from the review: "a rule that finds this on the first day".

## 2. The sentence

> Somebody gives consent to an app that may read mail, files or the directory of **others**.

## 3. Is it in the log?

Yes: audit log of the login service, `Consent to application`. Arrives after 2 to 14 minutes. The rights are in a text with JSON in it.

## 4. How often?

30 days: 214 consents. 7 a day. Too many for waking somebody. By right:

| Right | Number |
|---|---|
| Only the own profile (`User.Read`, `openid`) | 171 |
| Own mails or files | 38 |
| **All** mails, files, directory | 5 |

The 5: three by the IT team, known. One: a tool of sales, 2 years ago forbidden. One: "Backup Pro".

So: only the last group. 5 in 30 days, about one a week.

## 5. First version

```kusto
AuditLogs
| where OperationName == "Consent to application"
| extend rights = tostring(TargetResources[0].modifiedProperties)
| where rights has_any ("Mail.Read", "Files.Read.All", "Directory.Read.All", "full_access_as_app")
```

Trial, in the **test tenant**: own app, consent to `Mail.Read` for all. Rings after 9 minutes. Good.

Two similar harmless ones: consent to `User.Read`: silent. Consent to own mails (`Mail.Read`, delegated): **rings**. Not good: 38 a month.

Difference: kind of consent. `Delegated` for one person, or `Application`, or for all (`AllPrincipals`).

## 6. Second version, and an old friend

With the condition: 5 in 30 days. But does it find "Backup Pro" in the old log? That is the real test.

**No.**

Why? The attacker did not use "consent". He added a right to an app that existed already: `Add app role assignment to service principal`. Another event, same effect. Our sentence had said "gives consent", and not "an app **gets** the right". Sentence changed:

> An app gets the right to read mail, files or the directory of others, no matter how.

Third version: three kinds of events. Finds "Backup Pro", day 1, 11:42. Ring: 11:54.

30 days: 8 hits, 6 by the IT team from one known account and one known machine. Exception for exactly this pair, until the end of the year.

## 7. Steps for the person

```
1. Which app, since when, which rights, who did it?
2. Is it on the list of approved apps? [link]
3. Who published it? Verified publisher? Made in the last 30 days?
4. Did it read already? Sign-ins of the service principal [query]
5. Not on the list: switch the app off (can be taken back), call the person, security-incident
```

A colleague who knew nothing tried it with an invented case: 7 minutes. Step 4 had a typing error in the query. Repaired.

## 8. Silent for two weeks, then live

Rang 2 times. One of the IT team (forgot to announce it), one a real new tool.

Each Monday at 7:00, a job in the test tenant gives an app this right and takes it away. If the rule does not ring within 20 minutes: message. In month 5, it did not. The maker had changed the name of a field. Nobody else would have noticed.

## 9. And prevention

A rule that rings is good. But since then, **only administrators** can give such rights, after a request. Since then: 0 hits in normal life. The rule stays, as the alarm for the fence.

## What to notice

- The first two versions would have missed the incident from which they came.
- The old log was the best test.
- The weekly trial found the silent death in month 5.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Decisions and numbers

## Who does the login?

| Way | Fits | Price |
|---|---|---|
| The built-in login of your framework | Most products with one application | You run updates and recovery |
| A login service, bought | Several applications, company customers, no one for care | Money for each user, and moving away is work |
| An open login server that you run | Strict data rules, and people who can run it | It must be updated at once when a hole is known |
| Written by yourself | Almost never | Every detail on this page is your work |
| Login by Google, Microsoft, Apple | In addition, to make it easy | If that account is lost, your account is lost too |

## The numbers

Checked on 2027-01-01. Look at the pages again before you build on them.

| Topic | Value | Source |
|---|---|---|
| Shortest password, only factor | 15 characters | NIST SP 800-63B-4 |
| Shortest password, with a second factor | 8 characters | NIST SP 800-63B-4 |
| Longest allowed | at least 64 | NIST SP 800-63B-4 |
| Rules for kinds of characters, regular change | not allowed to demand | NIST SP 800-63B-4 |
| Failed tries for one factor in a row | at most 100, lower is allowed | NIST SP 800-63B-4 |
| Session for medium protection (AAL2) | at most 24 hours in total, 1 hour without activity (recommended) | NIST SP 800-63B-4 |
| Session for high protection (AAL3) | at most 12 hours in total, 15 minutes without activity | NIST SP 800-63B-4 |
| Codes by text message or voice | 10 minutes | NIST SP 800-63B-4 |
| Argon2id | 19 MiB, 2 rounds, 1 lane as the minimum | OWASP |
| Session number | at least 64 bits of real chance | OWASP |

NIST writes for authorities of the United States. For a shop, 30 days of staying signed in can be right, if dangerous actions ask again. Decide it by the harm, and write the reason down.

Pages: [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), OWASP about [password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) and [recovery](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html).

## Which second factor?

| Factor | Stops a stolen password | Stops a false page |
|---|---|---|
| Passkey, security key | yes | yes, it is bound to your address |
| App with a changing code | yes | no, the code can be passed on at once |
| Message in an app, "yes, that is me" | yes | partly, if it shows a number to compare |
| Text message | mostly | no, and phone numbers can be stolen |
| Mail | only if the mailbox is safe | no |

## Session: cookie or token?

For a web page: a random number in a cookie, and the session in the database. It can be ended at any moment. A signed token such as JWT is useful between services. If you use it for people, keep it short, a few minutes, and renew it through something you can switch off. Otherwise "sign out everywhere" is not possible.

## Login by another provider (OIDC)

Use a maintained library, the code flow with PKCE, an exact list of return addresses, and check issuer, receiver and the one-time value. Connect accounts by the **number** the provider gives, not by the mail address. Someone else may own this address there.

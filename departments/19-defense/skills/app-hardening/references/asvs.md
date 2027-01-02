# OWASP ASVS, and what comes first

ASVS is a free list of requirements for web applications, made by OWASP. Version 5.0.0 has 17 chapters and three levels. Each higher level contains the lower ones. It says **what** must be true, not how you build it, so it fits every language.

Checked on 2027-01-01: the [list on GitHub, version 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en). Use the exact text there. The numbers changed since version 4, so do not reuse old lists of numbers.

## The chapters in the order of work

| First | Chapter | In one sentence | Here |
|---|---|---|---|
| 1 | V8 Authorization | The server decides for each record who may do what | `access-design` |
| 2 | V6 Authentication, V7 Session management | Login, recovery, sessions that end | `login-protection` |
| 3 | V1 Encoding and sanitization | Foreign text never becomes a command | [blocks](blocks.md) |
| 4 | V2 Validation and business logic | Values, order of steps, limits | [blocks](blocks.md), `api-protection` |
| 5 | V13 Configuration | Secrets, debug, outgoing calls | [blocks](blocks.md) |
| 6 | V12 Secure communication | TLS everywhere, also inside | `tls-certificates` |
| 7 | V4 API and web service, V3 Web frontend security | Headers, content types, limits | `api-protection` |
| 8 | V5 File handling | Uploads and downloads | [blocks](blocks.md) |
| 9 | V14 Data protection | Less data, shorter kept, not in caches | `data-privacy` |
| 10 | V16 Security logging and error handling | You see it, and errors say little | `security-logging` |
| 11 | V15 Secure coding and architecture | Packages, old parts, separation | `dependency-risk` |
| 12 | V11 Cryptography | Known methods, no own inventions | see below |
| If used | V9 Self-contained tokens, V10 OAuth and OIDC, V17 WebRTC | Tokens, login by others, calls in the browser | `login-protection` |

## How to use it without drowning

1. Choose the level. Write the reason in one sentence.
2. Take one chapter a week. For each requirement: **yes** with a test, **no** with a date, or **does not apply** with a reason.
3. Put the "yes" into the list of `security-acceptance`, so that it stays true.
4. Do not copy the text of the standard into your papers. Use the number and your own words.

A first pass for level 1 takes a small team about a week of work, spread over a month. That is an estimate, and old code takes longer.

## Cryptography in five sentences

Do not invent anything. Use the library of your platform with its defaults. Passwords are hashed with a slow method made for passwords (see `login-protection`), never encrypted. Data is encrypted with a mode that also notices changes, such as AES-GCM. Keys live in a key service, apart from the data, and someone has tried to change one.

## What ASVS does not tell you

Which three things matter most for **your** application. That comes from the threat model. An application can fulfil 300 points and still pay out money twice, because no one wrote down that this must never happen.

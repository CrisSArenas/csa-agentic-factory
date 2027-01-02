---
name: app-hardening
description: "Makes a web application hard to attack by design and by settings: input and output, uploads, secrets, encryption, headers, errors, logs and the build, sorted by effect and proven with tests. Use when building or strengthening an app, for security headers and CSP, unsafe uploads, error pages that say too much, a list based on OWASP ASVS, or 'how do we make this secure before launch?'."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# App hardening

A safe application is mostly the result of a few decisions that are made once and hold everywhere. This skill puts them in order: first what stops whole groups of attacks, then the settings, then the details. It builds protection. Looking for existing holes is the work of `security-audit`.

## When to use

- A new application, before the first user
- An old one should become safer, with limited time
- Headers, content security policy, uploads, error pages
- A customer asks for OWASP ASVS
- Not for who may see what. That is `access-design`. Not for the login itself: `login-protection`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Reading code and settings, checking your own pages | New packages, changed encryption of stored data |
| Changes in a branch, tests | Switching on a strict header in production |
| A policy that only reports | Refusing input that partners send today |

## Steps

### 1. Know what you protect

Three sentences: which data, who could want it, what may never happen. If they do not exist, run `threat-model` first, for one hour.

### 2. Choose the level

OWASP ASVS 5.0 has three levels. Level 1 is the floor for everything on the internet. Level 2 fits applications with personal data or money. Level 3 is for the few where people or whole companies depend on it. Write the level down with a name behind it.

### 3. Do the large things first

Each of these removes a whole group of mistakes:

| Decision | Where | What it removes |
|---|---|---|
| Queries only with parameters | Data layer, one place | Text that becomes a command for the database |
| Output is escaped by the framework, no raw HTML | Templates | Foreign scripts in your pages |
| Input is checked once at the border with a schema | Entrance of each route | Surprises further inside |
| Secrets come from a store, never from code | Start of the program | Leaked keys |
| Rights are checked in one layer | Before the data is loaded | Foreign records |
| No outgoing call to an address from a user, or only from a list | One function for calls | Your server used against your own network |

Details and code: [building blocks](references/blocks.md).

### 4. Set the headers

Begin with the safe set from [building blocks](references/blocks.md). Run the content security policy in "report only" for two weeks, repair what it reports, then switch it on. Check the result:

```
curl -sI https://YOUR-APP/ > headers.txt
python scripts/headers_check.py headers.txt
```

### 5. Close the quiet sides

Error pages say a number, not a path or a query. Debug is off, and the start fails if it is on in production. Uploads get a new name, a limit and a place from which nothing is executed. Administration has its own address.

### 6. Protect the way to production

Fixed versions, a review for each change, checks that must pass, few rights for the pipeline. `pipeline-audit` and `dependency-risk` cover these.

### 7. Make each protection provable

For every line one test that fails when the protection is missing. Collect them with `security-acceptance`. A protection without a test disappears with the next rebuild, and no one notices.

## Done when

- Level and three sentences are written down, with a name
- The six large decisions hold in one place each, and a search finds no exceptions
- The header check is clean, and the policy is switched on, not only reporting
- Each protection has a test that was red once

## Common mistakes

- Beginning with headers, because they are easy, while queries are still glued together.
- A content security policy with `unsafe-inline`, which switches most of it off.
- A list of forbidden characters instead of a list of allowed values.
- Checks only in the browser.
- Hardening once, and no test that keeps it.

## Files

| Open | When |
|---|---|
| [references/blocks.md](references/blocks.md) | Building each protection, with code and headers |
| [references/asvs.md](references/asvs.md) | The 17 chapters, and what comes first |
| [references/failures.md](references/failures.md) | A protection breaks something or does nothing |
| [references/example.md](references/example.md) | One application in five days |

# Questions for each type of code

Choose the parts that fit the unit. Each part has: what to ask, what safe code looks like, and where the weak place usually is. The numbers are names from the public [CWE list](https://cwe.mitre.org/). Use them in the finding.

## 1. Who may do this? (CWE-862, CWE-863, CWE-284, CWE-306)

The most important part. Broken access control is first in the [OWASP Top 10 of 2025](https://top10.owasp.org/2025/), and also first in the [API list](https://api-security.owasp.org/editions/2023/en/0x00-header/).

- Who can call this address? Is the login checked here, or does everybody believe that someone else does it?
- Does the **object** belong to this user? Look at each place where an id comes from outside.
- Is there a difference between reading, changing and deleting?
- Can a normal user send a field that only an admin should set, such as `role`, `price` or `owner_id`?
- Do exports, search, file links, notifications and old versions have the same check?
- What can a user still do after the role was taken away?

**Safe looks like this:** the query itself contains the owner: `where id = ? and account_id = ?`.

**Weak place:** the list shows only your objects, but the address for one single object takes any id.

**How to search:** list all entrances in a table: address, login needed, role, check of the object, line. The empty cells are your findings.

## 2. Does outside text become a command? (CWE-89, CWE-78, CWE-94, CWE-79)

Follow each value from outside to where it is used.

| It reaches | Danger | Safe |
|---|---|---|
| A database query | It changes the query | Parameters. For column names and sort order: a fixed list |
| A shell command | It adds a command | No shell. Program and arguments as a list. Watch values that begin with `-` |
| `eval`, templates, expressions | It runs as code | Never from outside |
| A page | It runs in the browser of another user | Automatic escaping. Look for the places that switch it off |
| A log | It fakes lines, or hides an attack | One record for each line, as data |

**Weak place:** values that were saved first, and used later. At the second place, nobody remembers that they came from outside.

## 3. Files and paths (CWE-22, CWE-434)

- Can a name contain `../`, an absolute path, or a link to another place?
- Is the path checked **after** it was made complete?
- When unpacking an archive: is every entry checked? What is the limit for size and number?
- Uploads: who chooses name, type and place? Can the server run the file, or the browser open it as a page?

**Safe:** the server chooses a random name. The original one is only text in the database.

## 4. The server calls an address (CWE-918)

- Can a user choose the address, or a part of it? Webhooks, previews, imports, PDF tools and logins through other providers.
- Is the **address behind the name** checked, and is exactly this one used? A name can change its address between check and use.
- Are redirects checked again?
- Can it reach the internal network, this machine, or the address of the cloud metadata?

**Safe:** a fixed list of allowed hosts, and a network rule that blocks the rest.

## 5. Data that becomes an object (CWE-502)

- Does the program load a format that can create objects or run code? For example `pickle` in Python, Java serialization, or YAML with the full loader.
- Is there a schema? What happens with unknown fields, deep nesting and very large numbers?

**Safe:** plain JSON with a schema and a size limit.

## 6. Login and sessions (CWE-287, CWE-384, CWE-307)

- Are passwords stored with a slow method made for passwords?
- What limits the number of tries, for each account and for each address?
- Is there a new session after login? Does logout end it on the server?
- Reset links: random, used once, and short-lived? Does the answer show if the account exists?
- Signed tokens: is the method fixed on the server? Are end date, receiver and sender checked?
- Can the second factor be skipped with a direct call to the next step?

## 7. Secrets and encryption (CWE-798, CWE-327, CWE-330)

- Are there keys in the code, in settings, in tests, in the build or in the history?
- Is there home-made encryption, an old method, or a fixed start value?
- Are random values for security made with the secure generator?
- Are secrets compared in constant time? Do they appear in logs or errors?
- Is the check of certificates switched off anywhere?

## 8. Money, limits and order (CWE-362, CWE-840, CWE-770)

- What happens when the same request arrives twice, or twice at the same moment?
- Negative numbers, zero, rounding, another currency?
- Can steps be skipped or repeated? Can a coupon be used after the order was cancelled?
- Is there a limit for size, number, time and cost for each user?

**Weak place:** first "is there enough?", then "take it away", as two separate steps. Both requests see "enough".

**Safe:** one step in the database: `update ... set balance = balance - ? where id = ? and balance >= ?`, and then check that one row changed.

## 9. Errors (CWE-209, CWE-703)

- What happens if the check itself fails with an error? Does the door stay open?
- Does the user see paths, queries or versions?
- Is an error caught and forgotten?

## 10. Settings, build and packages (CWE-16, CWE-1104)

- Is debug on? Default passwords? Open admin pages? Too many rights for the database user?
- Which origins may call the API from a browser, with cookies?
- Build: can a stranger's pull request reach secrets? Use `pipeline-audit`
- Packages: use `dependency-risk`

## 11. AI and agents

- Can text from outside reach a model that has tools or private data?
- Is the output of the model used in a query, a command or a page without a check?
- Are the rights of the **user** checked in the tool, or only the rights of the agent?
- Names for findings: the [OWASP list for LLM applications](https://genai.owasp.org/top-10-for-llm-applications-2026/) and the [list for agentic applications](https://genai.owasp.org/top-10-for-agentic-applications-2026/). Use `ai-threat-model`

## 12. C, C++ and unsafe code (CWE-787, CWE-416, CWE-190)

- Who checks the length before writing? Can the calculation of the size overflow?
- Who owns the memory, and who uses it after it was freed?
- Is there an automatic test with random input (fuzzing) for each parser?

## More depth

For a complete list of requirements use the [OWASP ASVS 5.0](https://asvs.owasp.org/). Level 2 is meant for most applications. For repairs, use the [OWASP cheat sheets](https://cheatsheetseries.owasp.org/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

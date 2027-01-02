# Building blocks

Each block: what it does, how it looks, how to prove it. The code is short on purpose. Use the way of your framework if it has one.

## Queries

```python
rows = db.execute("SELECT id, total FROM orders WHERE customer_id = %s AND status = %s", (customer_id, status))
```

Names of columns cannot be parameters. Take them from a fixed list: `SORT = {"date": "created_at", "total": "total"}`, and refuse everything else. **Proof:** a search for string building near `execute`, `query` and `raw` finds nothing.

## Input

```ts
const Order = z.object({ articleId: z.string().uuid(), count: z.number().int().min(1).max(99) }).strict();
```

`strict()` refuses extra fields, so that no one can send `price` or `role` along. **Proof:** a request with an extra field gets 400.

## Output

Let the framework escape. Raw HTML (`innerHTML`, `dangerouslySetInnerHTML`, `|safe`) only for text that passed a maintained cleaner, in one function. **Proof:** a name such as `<b>x</b>` appears on the page as text.

## Calls to other addresses

If a user gives an address, compare the host with a list of allowed ones, **after** resolving redirects, and refuse private networks. Better: let them choose from a list. **Proof:** an address inside your own network is refused.

## Uploads

| Rule | Reason |
|---|---|
| Limit for size and number | One user must not fill the disk |
| Kind is read from the content, not from the name | The name is only text |
| New random name, the old one only as a label | No tricks with paths |
| Stored outside the web folder, or in a bucket of its own | Nothing is executed |
| Served with `Content-Disposition: attachment` and from another domain | It cannot act inside your pages |

## Secrets

Read at the start, from a store or from the environment. The program refuses to start if one is missing, and names it without a value. **Proof:** `git grep` and the secret scan are clean, also in the history.

## Headers

```
Strict-Transport-Security: max-age=63072000; includeSubDomains
Content-Security-Policy: default-src 'self'; script-src 'self' 'nonce-RANDOM'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: geolocation=(), camera=(), microphone=()
Cross-Origin-Opener-Policy: same-origin
```

Cookies of a session: `Secure; HttpOnly; SameSite=Lax; Path=/`, with a name that begins with `__Host-`. Begin `max-age` small, for example 300, and raise it when everything works: browsers remember it for the whole time. Remove `Server` and `X-Powered-By`.

## Errors and logs

The user sees: "Something went wrong. Number 8F2C." The log has the number, the time, the route and the user id. Never passwords, tokens, card numbers or complete requests.

## Official pages

Checked on 2027-01-01: [HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), [file upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), [calls to other addresses](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), [logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), all by OWASP.

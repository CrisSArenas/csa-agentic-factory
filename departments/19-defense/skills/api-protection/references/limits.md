# Limits, keys and webhooks

## How to find the number

1. Take the busiest **normal** user of the last 30 days, for each route. Not the average.
2. Multiply by about three. That is the first limit.
3. Add a second one for a longer time, because patient programs stay below the first.
4. Calculate the worst case: limit x accounts that one person can make x cost of one call. If this number hurts, add a limit for everyone together.

| Route | Busiest normal user | Limit |
|---|---|---|
| Product list | 40 a minute | 120 a minute, 3,000 a day |
| Login, by account | 4 in ten minutes | 10 in ten minutes, then slower |
| Code by text message | 2 an hour | 3 an hour for each number, 300 a day for everyone |
| Export | 3 a day | 10 a day, 1 at the same time |
| AI answer | 30 a day | 100 a day, and 20 in money for everyone each hour |

The table is an example. Your own log decides.

## Which way of counting

| Way | Behavior | Use it for |
|---|---|---|
| Fixed window | Simple. At the border of two windows, double the number passes | Long times, such as a day |
| Sliding window | Even | Most routes |
| Bucket of tokens | Allows a short burst, then an even flow | Partners and apps |
| Number at the same time | Counts what is running | Expensive things such as exports |

Counting must happen in one place for all servers, such as Redis or Valkey, in one step. If this place is down, decide beforehand: let everyone in (a product list), or no one (codes by message).

## Answers

```
HTTP/1.1 429 Too Many Requests
Retry-After: 42
Content-Type: application/problem+json

{"title": "Too many requests", "detail": "Please wait 42 seconds.", "status": 429}
```

## When the whole system is too full

Decide beforehand what may fail. Write the routes into three groups: **must** (order, pay, login), **should** (search, lists) and **may** (recommendations, statistics). Under load the third group answers 503 at once, then the second. A fast "not now" is better than twenty seconds of waiting, because waiting requests fill everything else.

## Keys for partners

- Create it so that it can be recognized: `acme_live_` plus 32 random characters. Secret scans then find it.
- Show it once. Store a hash, the last four characters, the owner, the rights, the end.
- Allow **two** valid keys for each partner. Then changing one is: create, switch, delete.
- Write the key's name to the log, never the key.

## Webhooks

```python
def genuine(raw: bytes, stamp: str, given: str, secret: bytes) -> bool:
    if abs(time.time() - int(stamp)) > 300:
        return False
    mine = hmac.new(secret, stamp.encode() + b"." + raw, hashlib.sha256).hexdigest()
    return hmac.compare_digest(mine, given)
```

Use the raw body, before any parsing. Store the number of the event under a unique index, answer 200 at once, and work afterwards. Each provider has its own form of the signature, so read their page.

## Official pages

Checked on 2027-01-01: OWASP API Security Top 10 from 2023, [API4 consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) and [API6 business flows](https://owasp.org/API-Security/editions/2023/en/0xa6-unrestricted-access-to-sensitive-business-flows/), and the [REST page](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html). The form of error answers is in [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457).

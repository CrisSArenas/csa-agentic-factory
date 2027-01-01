# Forms of a careful release

| Form | How | Good for | Price |
|---|---|---|---|
| Switch | The code asks: new or old? | Functions, rebuilds | Two ways in the code for some time |
| Small share (canary) | Some servers or users get the new version | Services with much traffic | Needs comparison of numbers |
| Two environments (blue and green) | New one beside the old one, then turn over | Quick way back | Double resources, one database for both |
| One after another (rolling) | Server by server | Usual updates | Old and new run at the same time |
| Shadow | New one calculates too, and only the old one answers | Rebuilds, calculations, models | Must have no effect outside |
| By groups | Team, friends, one country, all | Products with people who talk to you | Groups are not like everybody |

## A switch

```python
def checkout(user, cart):
    if flags.on("new_checkout", user.id, default=False):
        return new_checkout(user, cart)
    return old_checkout(user, cart)
```

Rules:

1. If the switch service fails, the **old** way is taken: `default=False`.
2. Ask at one place, and not at twelve.
3. The same person always gets the same answer. Otherwise the page changes with each click.
4. Each change is recorded: who, when, from, to.
5. Name, owner, date for removal: in one list.
6. Both positions are tested, as long as both exist.

## Choosing a share

Calculate from the identity, and not by chance at each call:

```python
import hashlib

def in_share(name, user_id, percent):
    digest = hashlib.sha256(f"{name}:{user_id}".encode()).hexdigest()
    return int(digest[:8], 16) % 100 < percent
```

With the name inside, it is not always the same people who get everything first. Those who were in at 1 percent are also in at 10 percent.

## Shadow

The new way gets a copy of the request, and the answer is thrown away. Only the difference is recorded.

- It must not send, pay, save or count anything
- It must not slow down or break the old way: time limit, and errors are caught
- It costs double: load on the database and on outside services
- Differences are looked at one by one. Sometimes the old one was wrong

For a calculation which must not change anything, this is the best form. You see thousands of real cases before one customer is affected.

## Data: widen, move, clean up

Old and new versions run at the same time. So:

1. **Widen:** add the new field, may be empty. Both versions can live with it.
2. **Write** both.
3. **Move** the old data, in small pieces.
4. **Read** the new one.
5. **Clean up:** the old field goes away, in a later release.

After each step, the previous version still works. More in `schema-change`.

## What cannot be released in steps

Mails to all, prices on paper, deletion, an app that users have installed. Here only the trial beforehand helps: a small group first, a second person reads it, and a delay during which you can still stop it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

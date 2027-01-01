# What can go

## Kinds of weight

| Kind | How you recognize it | What you do |
|---|---|---|
| Dead | No caller, a switch that has been off for a year | Delete |
| For later | Option with one value, a parameter that is always the same | Fix the value, delete the option |
| Passing on | A function that only calls another one | Call directly |
| One user | Interface with one implementation, factory for one product | Use the thing directly |
| Built twice | Own function for something the language or project has | Use the existing one |
| Same thing twice | Two copies that always change together | Merge |
| Impossible case | Check for something that cannot happen here any more | Delete, if the entrance checks it |
| Comment as crutch | A comment explains a bad name | Better name, comment away |
| Deep nesting | Four levels of `if` | Treat special cases first and leave early |
| Flag | `save(data, true, false)` | Two functions with clear names |

## Before and after

**Leave early**

```python
# before
def price(user, item):
    if user is not None:
        if item.active:
            if user.member:
                return item.price * 90 // 100
            else:
                return item.price
        else:
            raise NotForSale(item.id)
    else:
        raise NotSignedIn()

# after
def price(user, item):
    if user is None:
        raise NotSignedIn()
    if not item.active:
        raise NotForSale(item.id)
    if user.member:
        return item.price * 90 // 100
    return item.price
```

The order of the checks stayed the same. This matters: otherwise somebody gets another error than before.

**Layer with one user**

```
before:  Route -> Controller -> Service -> Manager -> Repository -> database
after:   Route -> orders.py -> database
```

Ask of each layer: what does it decide? "Nothing, it passes on" means that it can go.

**Use what exists**

```javascript
// before: 14 lines that group by a field
// after
const byTeam = Object.groupBy(people, p => p.team);
```

Check first that the installed version and the supported browsers know it.

## What should not go

- Checks where data from outside comes in
- Checks of rights, even if "the page does that already"
- Time limits, repeats, locks. They are for the day when something fails
- Handling of old data that still lies in the database
- Messages for the log that the people on duty use
- Accessibility attributes

## Two similar places

Merge only if they change **for the same reason**. An address on an invoice and an address on a parcel look the same today. Tomorrow, one of them needs a tax number. The wrong common function collects flags and becomes heavier than two copies. Rule of thumb: merge at the third copy, not at the second one.

## Measuring

Lines are only a hint. Better questions:

- How many files do I open to follow one click?
- How many things must I know at the same time?
- How many places do I change for one new field?

Write down two of these numbers before and after.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

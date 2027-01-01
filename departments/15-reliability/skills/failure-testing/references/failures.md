# What is mostly found

## A. The switch-over works, and the program does not

The database has a new main machine after 30 seconds. The program goes on talking with the old one: dead connections in the pool, names remembered forever, no second try.

**Repair:** test a connection before use, a maximum age (30 min), patience for connecting (2 s), one retry for things that may be repeated.

## B. There is no patience

The default of many libraries is: wait forever, or for minutes. One slow service holds all threads. Then also the pages are dead that do not need it at all.

**Repair:** a limit for **each** call to the outside. Own small pools for each one (bulkhead). After many errors: do not ask for some seconds (circuit breaker).

## C. The plan B was never ready

- The answer from the cache is three years old, and has another form.
- The flag for emergencies needs the service that is down.
- The second provider has an ended key.
- The fallback has a tenth of the size.

**Repair:** use plan B in normal life, for 1%.

## D. The repeat makes it worse

Three layers, three times: 27. And everything that is paid is paid twice.

## E. It comes back, but not by itself

After the end of the fault, somebody must restart something. At night, this is the difference between 2 minutes and an hour.

## F. Nobody was told

The alarm did not ring, went to an old list, or came 20 minutes after the first customer. Often this is the most valuable find of the day.

## G. "Optional" parts are not optional

Without the service for recommendations, the product page does not load. Without the one for statistics, nobody can log in. For each arrow: must, or nice? And then prove the "nice".

## When experiments go wrong

| What happened | How to prevent it |
|---|---|
| The network was slow, and the command for the end did not get through | End by timer, set **before** |
| Test environment, and it used the production queue | Look at all arrows. Who is at the other end? |
| A second fault happened at the same time, a real one | Stop first, then look. Everybody knows that an experiment is running |
| Harm was 1%, and these were the three largest customers | Who is in the 1%? |
| After the end, everything was green. The next day, 300 orders were missing | Compare data, not only look at graphs |
| Nobody had told support | Notice and number, one day before |
| The team was afraid after it | Begin smaller. And praise the find |

If it got out of hand: it is an incident. Lead, messages, review. Say openly that it was an experiment. That is better than being found out.

## Nothing was found

Three times? Good. Then larger, or another kind: slow instead of dead, two at once, without the expert. Or the sentence was too soft: "the system goes on somehow".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

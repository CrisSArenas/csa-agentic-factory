---
name: streaming
description: "Builds data flows that react within seconds and stay correct with late, repeated or unordered events. Use when a batch every few minutes is truly not fast enough."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Streaming

## When to use

- Someone acts on the data within seconds, such as fraud or live tracking.
- If five minutes is fine, build a batch pipeline. It is simpler and cheaper.

## Steps

1. Write the promise: how fast, how much, what may be lost. The last answer is usually "nothing".
2. Give each event an id, a time when it happened and a version of its shape.
3. Choose the key that keeps related events in order.
4. Assume that every event can come twice. Save by event id, so a repeat changes nothing.
5. Decide how long you wait for late events, and what happens with later ones.
6. Put events that cannot be read in a side queue, with the error.
7. Watch the delay between events and processing. Alert when it grows.
8. Practise a replay from yesterday.

## Time has two meanings

Use the time when something **happened** for the numbers. Use the time when it **arrived** only for watching the system.

## Done when

- Sending the same events twice gives the same result.
- A stopped consumer catches up without loss.
- A replay was tried.

## Common mistakes

- Trusting the words "exactly once" without checking the last step.
- One broken event that blocks everything behind it.
- Changing the shape of events without a version.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

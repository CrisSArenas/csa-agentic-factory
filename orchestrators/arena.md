# Arena

Several agents solve the same problem in separate copies. A judge chooses the best one, and good ideas from the others are added.

```
            +-> solution 1 --+
problem ----+-> solution 2 --+-> judge -> best one + good ideas -> check
            +-> solution 3 --+
```

## Use it when

- There is no obvious best way.
- The choice matters for a long time, such as a design, an algorithm or an important screen.

## How to run it

1. Write the rules for winning before anyone starts. Do not show them to the builders.
2. Give each builder the same goal and a different direction, for example "simplest", "quickest" and "most flexible".
3. Everyone works in a separate copy.
4. Run the same checks on all solutions. Remove the ones that fail.
5. Let a fresh agent judge with your rules. Hide who made what.
6. Take the winner. Add single good ideas from the others by hand.
7. Run all the checks again. The mix is a new solution.

## Example

Three versions of a search: one with plain SQL, one with a search library, one with a service. The rules are correct results, speed with a million rows, and effort to maintain.

## Watch out

- It costs as many times more as there are builders. Use it for decisions, not for daily work.
- Mixing everything from everybody. You get the weaknesses too.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Patterns, and what they cost

Price as a multiple of one agent, rough. Measure your own.

| Pattern | For | Price | Breaks by |
|---|---|---|---|
| **Helper** | Reading much, side question | 1.2 to 2 | Order without knowledge |
| **Side by side** | Many equal, independent parts | about 1 for each part, time falls | Parts that do depend on each other |
| **Builder and checker** | Mistakes are expensive | 1.5 to 2.5 | Checker is too friendly, or never satisfied |
| **One divides, several work** | Parts are not known before | 3 to 10 | Bad cutting, unclear seams |
| **Stages** | Each needs the result before, own check between | 1 to 3 | Mistake of stage 1 goes through all |
| **Several proposals, one choice** | Many good ways, choosing is easier than making | N | The choice has no measure |
| **Discussion** | Seldom | N x rounds | Agrees with the loudest |

Programs do a lot of it better: loops over parts, collecting, sorting out doubles, counting. An agent only where judgment is needed. "For each file: one call" is a loop in code, and not a manager.

## Questions for choosing

1. Do I know the parts beforehand? Yes: side by side, by code. No: one that divides
2. Do parts need each other? Yes: one after the other, or one agent
3. Is it about a second opinion? Checker, with a fresh window
4. Is it about finding, and is missing bad? Several with **different** views, then join
5. Is it about deciding? One

## Different views

Three checkers with the same order find the same. Give each one its own lens: security, wrong numbers, missing cases. Then collect, take out doubles, and let a last one try to **disprove** each find.

## How many at once?

As many as you can check, as limits of the provider allow, as are independent. 3 to 8 is usual. 50: only for equal small parts, with checking by code.

## Different models

Large one divides and decides, small one works on small clear parts. Good if the parts can be checked. Measure: small ones that need two tries are not cheaper.

## Deep hierarchies

Manager -> lead -> builder -> helper. Each floor loses knowledge and adds waiting. Two floors are enough nearly always. In this framework: one manager starts, leads only **plan**.

## Long ones

Days, many parts: state in a table, program goes through the list, each part a fresh window. That is hardly "multi agent" any longer, it is a pipeline. And that is good.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

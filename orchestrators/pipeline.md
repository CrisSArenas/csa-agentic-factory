# Pipeline

Work moves through steps in a fixed order. Each step receives a checked result.

```
planner -> builder -> tester -> reviewer -> owner
```

## Use it when

- Each step needs the result of the one before.
- Each step needs a different skill.

## How to run it

1. Write the steps, and one owner for each.
2. Define what each step hands over, as a file with fixed parts.
3. Put a check between the steps. Bad input must not travel on.
4. Start step one. When its check passes, start the next with the file, not with the whole conversation.
5. When a step fails, go back one step with the exact reason. Twice at most, then ask the owner.
6. Save every handover, so that you can continue from the last good one.

## Example

| Step | Agent | Hands over | Check |
|---|---|---|---|
| 1 | `data-modeler` | Table definitions | The keys are unique |
| 2 | `pipeline-builder` | Job and test | A second run changes nothing |
| 3 | `data-quality-checker` | Checks | Each check has failed once |
| 4 | `review-lead` | Verdict | Ready |

## Watch out

- A small mistake in step one is a large one in step four. Check the early steps harder.
- If two steps always go back and forth, make them one step.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

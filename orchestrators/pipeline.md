# Pipeline

Work moves through steps in a fixed order. Each step receives a checked result.

```
planner -> builder -> tester -> reviewer -> owner
```

## Use it when

- Each step needs the result of the one before
- Each step needs a different skill

## Say this to begin

```
Use the pipeline orchestrator. Steps: 1. ... 2. ... 3. ...
Each step gives the next one a file, not the conversation. Between two steps stands a check.
If a step fails, go back one step with the exact reason. Twice at most, then ask me.
```

## How to run it

1. Write the steps, and one owner for each.
2. Define what each step hands over, as a file with fixed parts.
3. Put a check between the steps. Bad input must not travel on.
4. Start step one. When its check passes, start the next with the file, not with the whole conversation.
5. When a step fails, go back one step with the exact reason. Twice at most, then ask the owner.
6. Save every handover, so that you can continue from the last good one.

## Example: a new table for sales

| Step | Agent | Hands over | Check |
|---|---|---|---|
| 1 | `data-modeler` | Table definitions | The keys are unique, on real data |
| 2 | `pipeline-builder` | Job and test | A second run changes nothing |
| 3 | `data-quality-checker` | Checks | Each check has failed once |
| 4 | `review-lead` | Verdict | Ready |

On the board it looks like this:

```
factory board add "Define table daily_sales" --agent data-modeler --files "models/**" --check "python checks/keys.py"
factory board add "Load daily_sales" --agent pipeline-builder --needs T-01 --files "jobs/**" --check "python checks/twice.py"
factory board add "Checks for daily_sales" --agent data-quality-checker --needs T-02 --files "checks/**" --check "python checks/all.py"
factory run story
```

## A good handover

```
Result:   table daily_sales, one row is one store on one day
Files:    models/daily_sales.sql
Proof:    python checks/keys.py: 41,220 rows, 0 doubles
Decided:  refunds count on the day of the refund (Ines, Tuesday)
Open:     store 12 has no data before March
```

Everything that is not in it is lost. So read it as someone who was not there.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| A large mistake in step four | A small one in step one | Check the early steps harder than the late ones |
| Two steps go back and forth | They are one job | Make them one step |
| The last step waits for days | One slow step, others idle | Cut the work into smaller portions that travel one by one |
| A step asks what was meant | The handover told a story | Fixed parts, as above |

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

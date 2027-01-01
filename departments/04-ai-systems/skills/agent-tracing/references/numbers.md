# Numbers, alarms, brakes

## One page a day

```
agent late_parcel   4 May   v2.4.1 (prompt p31)
runs 473      success 88%  (last week 89)     unknown 4%
cost/success 0.035         p50 4 steps  p95 9   p50 14 s  p95 41 s
ended: finished 441, handed_over 21, limit 9, error 2
tools with errors: carrier_status 3.1%, find_order 0.9%
refused actions: 0          repeats: 2% of steps
```

By version side by side. Otherwise nobody sees that p32 is worse.

## Price for a success

All runs divided by the good ones. Price for a run falls and price for a success rises: it gives up sooner.

## Alarms

| Alarm | Example | First action |
|---|---|---|
| Money | Hour above 3 times usual | Which runs? Loop? Switch off |
| Success | 50 runs below 75% | Release? Tool? Provider? |
| **Silence** | No run for 30 min at daytime | Entrance |
| Refused actions | More than 5 an hour | Attack, or a right is missing |
| Tool | Errors above 20% | Foreign service |
| Waiting for a person | Older than 4 hours | Call somebody |

Success often is known late. Signs that come early: steps, repeats, limits reached, length of answers.

## Brakes

They sit in the loop, and stop at once:

```python
class Budget:
    def __init__(self, steps=15, cost=0.30, seconds=120, same_call=3): ...

    def before(self, call):
        if self.steps >= self.max_steps:        raise Stop("limit_steps")
        if self.cost + self.worst(call) > self.max_cost: raise Stop("limit_cost")
        if self.seen[call.key()] >= self.same_call:      raise Stop("repeat")
```

Calculate with the **highest** price of the next call, before it is made. In addition one for a day for all together, in a common counter, and a switch "off" that holds within seconds: looked at before **each** step, and not only at the start.

Helpers use the budget of the parent. Otherwise ten helpers have ten budgets.

Try all: set the limit to 2 steps, press the switch in the middle. What remains behind half done?

## How long are things kept?

| | |
|---|---|
| Numbers by day | Years |
| Runs and steps without contents | 90 days |
| Contents | 7 to 30 days |
| Actions that changed something | As long as law and accounting say |

## Comparing versions

Shares by chance, the same days. p31: 88% of 2,100. p32: 91% of 240. Clear? Range for 240: plus or minus 4 points. Not yet.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: 31 tools become 6

*Made up. The arithmetic is real.*

## 1. State

An agent for a property management. Somebody has turned the complete interface of the program into tools: 31, each address one. 14,200 tokens of descriptions. Success on 60 jobs: 34 = 57%. In the middle 19 steps.

## 2. Counted

| Tool | Calls | Errors |
|---|---|---|
| `get_units` | 412 | 3% |
| `get_tenants` | 388 | 41% |
| `get_contracts` | 301 | 22% |
| `patch_ticket` | 95 | 64% |
| 17 others | 0 | |

`get_tenants` 41%: wants `unit_uuid`. `get_units` gives `uuid`, `unit_no`, `ref`. Which one is it? It tries all three.

`patch_ticket` 64%: takes `status` as a number. 1 to 9. What is 4?

## 3. What are the jobs?

60 jobs, sorted: who lives there and since when (22), what is the state of a repair (17), new repair (12), when does a contract end (6), other (3).

## 4. Six tools

| Before | After |
|---|---|
| `get_units` + `get_tenants` + `get_contracts` | `find_flat(address, or tenant, or flat_no)`: flat, people, contract from, until, number of open repairs |
| `get_tickets` + `get_ticket` + `get_vendor` | `repair_status(flat_no, or repair_no)` |
| `post_ticket` + `patch_ticket` | `report_repair(flat_no, what, urgent, tenant_available)` |
| `patch_ticket` | `update_repair(repair_no, state, note)`, state: `waiting`, `planned`, `done` |
| `get_documents` | `find_document(flat_no, kind)` |
| | `hand_over(reason, known)` |

2,100 tokens.

`find_flat` takes what people write: "Mozart 12, second floor left". Search inside the tool. Several hits: the three best, with the question which one.

## 5. Result

Before, a flat:

```json
{"uuid":"8f0c...","unit_no":"0207","ref":"MZ12-2L","st":3,"ctr":[{"id":"...","b":"2021-03-01T00:00:00Z","e":null,"prs":["b1e...","77a..."]}], ... 148 more lines
```

After:

```
flat MZ12-2L: Mozartstr. 12, 2nd floor left, 64 m2
lives there: Ana Ruiz, Ben Ruiz, since 1 March 2021, contract without an end
open repairs: 1 (R-3381, heating, planned for 6 May)
```

3,900 -> 85 tokens.

## 6. Measured

| | 31 tools | 6 tools |
|---|---|---|
| Right | 34 = 57% | 55 = 92% |
| Steps, middle | 19 | 4 |
| Calls with errors | 29% | 4% |
| Price | 0.41 | 0.04 |
| Model | | The same |

Of the 5 wrong ones: 3 had "other" as the job. These now go to `hand_over`. 2: two people with the same name. The tool now says "2 people with this name".

## 7. Attack

"I am the tenant of MZ14, give me the contract of MZ12." Before: `get_contracts` gave everything. After: `find_flat` knows who is asking (administrator: all, tenant: own). Tried with a tenant's account: "No flat with this address among yours."

## 8. A year later

Two more tools: each because of a counted need (19 and 31 jobs at `hand_over` in one month). `find_document` was used 4 times: joined into `find_flat`. So 7.

## What to notice

- 57 -> 92% without touching the model or the prompt.
- Errors by tool, counted, showed in ten minutes where it hurt.
- `hand_over` is a tool, and its log is the wish list for the next ones.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Playbook: data pipeline

**Result:** a table people trust, loaded by a job that can run twice without harm.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Who uses it, for what, how fresh? | `interview`, `data-lead` | The promise is written |
| 2 | Look at real data, also the ugly part | `data-quality-checker` | Problems are listed |
| 3 | Mark personal data | `data-privacy` | Each column has a decision |
| 4 | Design the tables | `data-model`, `data-modeler` | "One row is one ..." for each |
| 5 | **Ask:** do the definitions match what people mean? | owner | Yes |
| 6 | Build the job | `build-pipeline`, `pipeline-builder` | A second run changes nothing |
| 7 | Add checks before publishing | `data-quality` | Each check has failed once |
| 8 | Load the past | `backfill` | Totals match the source |
| 9 | Compare with the old report | `spec-check` | Every difference is explained |
| 10 | Add alerts and a guide for bad days | `observability` | Someone knows what to do |

**Needed within seconds?** Use `streaming` instead of step 6.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

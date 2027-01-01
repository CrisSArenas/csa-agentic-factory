# Playbook: answers from documents

**Result:** an AI that answers from your documents, shows its source, and says when it does not know.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Is AI needed, or is a good search enough? | `ai-lead` | Decided with a reason |
| 2 | Collect 30 real questions with their answers | `evals`, `eval-engineer` | 5 of them have no answer |
| 3 | Who may see which document? | `data-privacy` | Rights are clear |
| 4 | Build and measure the search | `rag`, `rag-builder` | The right piece is found often enough |
| 5 | Pick the model | `model-choice` | Tested on your questions |
| 6 | Write the answer prompt | `prompt-design` | Correct, with a source |
| 7 | Check the output in code | `output-guardrails` | Bad output is stopped |
| 8 | Test hidden instructions in documents | `injection-test` | No real effect |
| 9 | Test rights with two users | `pentest-access` on your test system | Nobody sees too much |
| 10 | Set limits on cost | `ai-cost` | The limit was tried |
| 11 | **Ask:** open it to the first users? | `rollout` | Numbers are good at each step |

**Bad answers?** Look at the search first. That is where most of the problems are.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

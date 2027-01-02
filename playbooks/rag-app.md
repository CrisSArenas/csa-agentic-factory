# Playbook: answers from documents

**Result:** an AI that answers from your documents, shows its source, and says when it does not know.

## Say this to begin

```
Use the rag-app playbook. WHO should get answers about WHAT, from WHICH documents.
Here are questions people really asked: THREE EXAMPLES.
Not everyone may see: WHICH DOCUMENTS. Measure the search before you write a prompt.
```

## The steps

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

## Two numbers, always apart

| Number | Question | If it is bad |
|---|---|---|
| Search | Is the right piece among the first ones? | Documents, cutting, search. Not the prompt |
| Answer | If the piece was there, is the answer right and supported? | Prompt, model, form of the answer |

Teams that look only at the final answer polish the prompt for weeks, while the search never found the page.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| "It says what was true last year" | Old versions are in the index | Delete or mark them. Each piece carries its date |
| It invents an answer | It may not say "I do not know" | Five questions without an answer in the test, and the sentence in the prompt |
| Names and numbers are not found | Search by meaning only | Add a word search beside it |
| A trainee can read salaries | Rights are checked after the search, or in the prompt | Filter **in** the search, by the person who asks |
| Good in the demo, bad on Monday | Questions were written by the builders | Collect them from mails and tickets |
| A document gives the model orders | Text was treated as an instruction | `agent-defense`: no tool, no way out, fixed form |
| The bill surprises | Twenty pieces for each question | Fewer, better pieces. Order for the cache: `ai-cost` |

## The smallest version

Thirty pages? Put them all into the prompt, and skip the search. Steps 1, 2, 3, 6, 7 and 11.

## What you have at the end

An answer with its source, a clear "I do not know", two numbers that anyone can measure again with one command, and a list of questions that your documents cannot answer. That list is often the most useful result.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

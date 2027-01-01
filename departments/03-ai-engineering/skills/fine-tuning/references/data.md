# Examples

The data is the model. All else is settings.

## Form

Exactly as later in use: the same system text, same marks, same order.

```json
{"messages": [
  {"role": "system", "content": "Sort the message. Answer with one word."},
  {"role": "user", "content": "<msg>Parcel arrived, but one shoe is missing</msg>"},
  {"role": "assistant", "content": "incomplete"}]}
```

Trained with the prompt A and used with B: bad. The chat form (template) must fit to the base model exactly: take the one that comes with the tokenizer.

## How many?

| Task | Begin with |
|---|---|
| Fixed form, style | 100 to 300 |
| Sorting into classes | 50 to 200 for **each** class |
| Judgment of experts | 500 to 2,000 |
| Small one imitates large one | Some thousand |

Train with 25, 50, 100% of it. Does the curve still rise? Then more helps. Is it flat? Then better ones, and not more.

## From where?

- Work that people have really done **and that was good**. Not all tickets, only those solved well
- Strong model makes drafts, people correct. Much quicker than writing. But: does anybody correct after the 50th?
- Generated ones: many different beginnings, otherwise all sound the same. Throw away nearly equal ones

## Cleaning

| Look for | Because |
|---|---|
| Same input, different outputs | It learns to throw dice |
| Nearly equal ones | Count too much. Compare by similar words or vectors |
| "As an AI language model ..." | Stolen from somewhere |
| Names, mails, numbers, keys | It can say them again later |
| Extremes of length | Cut off? |
| Share of each class | 92% "other": it will always say "other" |

Read 100 by chance, and the 20 that the first trained model got wrong: half of these are mostly mistakes in the **data**.

## Also in there

- "I do not know", "that is not possible": 5 to 10%
- Difficult ones at the border
- Things that it shall refuse
- Some general tasks (5 to 10%), so that it does not forget

## Splitting

By what is **new** in life: other customers, later time, other documents. Then look for doubles between the piles, also nearly equal ones:

```python
def shingles(text, n=5):
    words = text.lower().split()
    return {" ".join(words[i:i + n]) for i in range(max(1, len(words) - n + 1))}

def alike(a, b):
    a, b = shingles(a), shingles(b)
    return len(a & b) / len(a | b)          # above about 0.6: look at it
```

## Version and rights

Each pile has a number and a check sum. Beside it: from where, who has allowed it, which persons, until when. If somebody demands deletion: `data-privacy`, requests.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

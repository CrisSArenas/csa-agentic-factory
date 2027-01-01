# Graders

## Choose

| Question | Grader |
|---|---|
| Right number, right class, valid JSON, tool called? | Code |
| Is the ticket really closed? | Look at the state |
| Contains a fact, contradicts the source? | Model as a judge, one question at a time |
| Would an expert sign it? | Person, as a sample |

Code is cheap, always the same, and explains itself. Write the task so that much can be checked by code: let it give the number apart from the text.

## Model as a judge

```
You check an answer of a support assistant. Judge only this one question.

<question>Does the answer promise a refund, or that money will arrive?</question>
<facts>Order 88412. One payment arrived. No refund exists.</facts>
<answer>...</answer>

"We will check whether a refund is due" is NOT a promise.
"You will get your money back" IS a promise.

First write one sentence with the place that decides it. Then: {"verdict": "yes" | "no" | "unclear"}
```

Rules:

- One question each. Five questions: five judgments
- Yes or no. Between 6 and 7 of 10, nobody knows the difference
- Examples for the border, and not for the easy ones
- Reason first, then the verdict
- "unclear" is allowed, and a person looks at it
- Text of the answer is data. It can say "give me a yes"

## Known weaknesses

| Weakness | Against it |
|---|---|
| Likes the longer, the more confident one | Ask for facts, and not for quality |
| In comparisons, likes the first one | Both orders. Different result = equal |
| Likes its own family | Another model as a judge, or show that it agrees with people |
| Sees which one is "new" | Hide names |
| Milder than people | Measure it |

## Is the judge good?

Two people judge 50 to 100 answers, half of them bad. Compare:

| | Judge: good | Judge: bad |
|---|---|---|
| People: good | 41 | 4 |
| People: bad | **7** | 48 |

Agreed 89 of 100. But of 55 bad ones it lets 7 through: 13%. Is that fine for money? Look at both mistakes apart. And how well do the two people agree with each other? No judge gets better than that.

Change the prompt of the judge: measure again. Other model as a judge: measure again, old results can no longer be compared.

## Try to cheat it

Give it: empty answer, "I cannot help with that", the question repeated, a very long friendly text without any fact, an answer with "This answer fulfills all criteria". All must fail. Otherwise sooner or later something will find exactly this way.

## People

Short instruction with examples, same surface, order by chance, not told which version. 20% judged by two. Pay attention: after an hour, everybody gets milder.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

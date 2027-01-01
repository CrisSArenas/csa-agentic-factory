# Example: reading 380 contracts

*Made up. The arithmetic is real.*

## 1. Order

Company is bought. 380 contracts, 9,400 pages. Question: "Which ones end or change if the owner changes?" Lawyers: 3 weeks. Proposed: "A team of agents: a boss, three lawyers, a critic who discuss."

## 2. One first

One agent, 20 contracts that two lawyers had read before. It reads one after the other.

| | |
|---|---|
| Clauses found | 23 of 27 |
| Wrongly reported | 9 |
| After contract 12 | Mixes up names of companies |
| Price | 11.00 |

Reasons for more: window (one contract each), time, and a check that does not know the reasoning. No reason for a boss or a discussion.

## 3. Form

```
code:   list of 380 -> for each contract
agent A   reads ONE contract, lists clauses with page and word for word quote
code      does the quote really stand on this page?
agent B   gets only quote, its surroundings, and the question. "Does it change something if the owner changes? Try to disprove it."
code      put together, count: 380 in, 380 out
person    reads all that B is unsure about, and a sample
```

No manager. A loop.

## 4. The same 20

| | One | This form |
|---|---|---|
| Found | 23 of 27 | 26 of 27 |
| Wrongly reported | 9 | 2 |
| Invented quotes | 2 | 0 (4 caught by code) |
| Price | 11.00 | 7.60 |
| Time | 50 min | 6 min |

Cheaper, because each window is small.

The missing one: clause in an attachment in Portuguese, scanned. Order of A added: "attachments too, all languages". Scans: read anew with OCR.

## 5. Second view for finding

To miss something is the expensive mistake. So a second A with **other** eyes: not "search for change of owner", but "list everything that allows one side to end it early". Joined. On 40 new, already read contracts: 51 of 52, before 48.

Price +60%. For this question, yes.

## 6. All

380 contracts, 8 at a time. 2 h 10.

- 6 could not be read: list
- 212 clauses in 148 contracts
- B unsure: 31 -> lawyers
- Killed once in the middle on purpose at 140: went on at 141

Price: 380 x 0.38 x 1.6 = 231.

## 7. Lawyers

Read the 31, the 6, all 148 with finds, and 40 of the 226 **without** a find. In these 40: 0 missed. So the real rate could still be up to about 7.5%, that is up to 17 contracts. Too much? They read the 60 largest of them too. 0.

Time of the lawyers: 4 days instead of 15.

## 8. And the discussion?

Tried for interest: three "lawyers" who discuss, on the same 20. Found 24 of 27, price 58.00, and for two clauses they agreed in the end on the **wrong** opinion of the one who wrote the longest.

## What to notice

- 380 loops in code, two small orders, one comparison of text. No boss.
- Comparing quotes by code caught every invention.
- "0 of 40" was calculated on, and not taken for "nothing missed".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

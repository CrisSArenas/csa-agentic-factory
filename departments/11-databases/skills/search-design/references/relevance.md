# Improving the order of the hits

## The list of test searches

One line for each search: the words, what the person wants, and rated documents. Ratings from 0 to 3 are enough:

| Rating | Meaning |
|---|---|
| 3 | Exactly this |
| 2 | Good, the person would be content |
| 1 | Related, but not what was asked |
| 0 | Wrong |

Who rates? Two people who know the customers, and not the developer. Where they disagree, talk about it: often the search words have two meanings, and that is a finding.

Clicks can help later. But people click what is on top, so clicks confirm the order of today. A language model can rate drafts. Check a sample of its ratings by hand before you trust the rest.

Keep a third of the list aside. Use it only at the end. Otherwise you tune for the test.

## Which number?

| Number | Question | Use for |
|---|---|---|
| Good hit in the first 3 | Did the person find something at once? | Shops, help pages |
| Precision at 10 | How many of the first ten are good? | Lists that people read through |
| Recall | How much of everything good was found at all? | Law, medicine, duplicates |
| Mean reciprocal rank | How high is the first good hit? | Search for one known thing |
| DCG, normalized | Are the best ones above the good ones? | Ratings from 0 to 3 |

`_rank_eval` calculates these. It also returns documents that nobody rated. Look at them: an unrated hit counts as bad, although it may be excellent.

With 60 searches, one search is 1.7 points. So a change from 80% to 82% proves nothing. Look at the list of changed searches.

## Where to turn, in this order

1. **Terms.** Do the words of the search and of the document meet? Use `_analyze` on both sides.
2. **Match rule.** Must all words match, or some? For many words, `minimum_should_match` such as `2<75%` is a fair start: up to two words all, above that 75%.
3. **Fields.** A hit in the title counts more than in the text. Start with 3 to 1, and not with 50 to 1.
4. **Phrases.** Words that stand together get a bonus in `should`.
5. **Outside signals.** Sales, date, stock. Weak, as a factor that grows slowly. Otherwise the bestseller is on top of every search.
6. **Second stage.** A reranking model for the first 50 hits. Only when 1 to 5 are done, because it cannot bring back what was not found.

Change one thing at a time, and run the list each time.

## Typical signs

| Sign | Usual cause | Look at |
|---|---|---|
| A code is not found, or finds a hundred others | The analyzer cuts it at hyphens or dots | `_analyze`. Give codes their own field |
| "shoes" finds other things than "shoe" | No stemming, or the wrong language | The analyzer of the field |
| A wrong word is found | Stemming is too strong: two words share one stem | A list of protected words, or an extra field without stemming with a higher weight |
| A search with more words finds less | All words must match, and one is unusual | `minimum_should_match` |
| A short document is always on top | The score prefers short fields | Often right for titles. Otherwise use less weight for that field |
| The order changes when you reload | Copies of a shard have different statistics, or equal scores | `preference` with the session id, and a last sort by id |
| A new document is not there | It was not refreshed yet | One second by default. Normal |
| Zero hits for a brand that exists | Synonym or spelling | The log of searches with zero hits. Read it every week |

Ask the engine why: `GET products/_explain/ID` with the query. It shows which field gave which part of the score.

## Synonyms

- In the search analyzer, with the filter `synonym_graph`. It can handle several words, and it is made for the search side.
- Two-way: `sofa, couch`. One-way: `iphone => iphone, smartphone`. A wrong two-way rule makes the specific search worse.
- Each rule needs a reason and a test search. A list bought from somewhere does more harm than good.
- Keep them as a managed set that can be changed without a rebuild, and keep the source in git.

## Typing errors

`fuzziness: "AUTO"` allows more errors for longer words. Use it only when the exact search found nothing or little. If it always runs, "red" also finds "bed". Never use it on codes and names of persons.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

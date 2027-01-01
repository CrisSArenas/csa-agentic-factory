# Hiding, and what it protects

| Way | Example | Protects | Does not |
|---|---|---|---|
| Leave it away | | Completely | |
| Group | 34 years -> 30 to 39, postcode -> first two digits | Well, if groups are large | Small groups |
| Cut off | `****6411` | For looking | With other columns |
| Random number, list apart | `p_8f2...` | Against those who do not have the list | It remains personal. Whoever has the list is back |
| Keyed hash (HMAC, key apart) | Same person, same mark | Like above, without a list | |
| **Simple hash** of mail, telephone | `sha256("ana@...")` | **Almost nothing** | All telephone numbers of a country are calculated in minutes |
| Encryption | | Against thieves of the disk | Against all who may read |
| Noise added to sums | Differential privacy | Well, with proof | Needs somebody who can do it |
| Invented data | | If not learned from real ones, completely | If learned: rare cases can come through |

## Small groups

Count before giving something out. Columns that others could know (age, place, gender, profession, date):

```sql
SELECT age_group, zip2, gender, COUNT(DISTINCT person_id) AS persons
FROM export_candidate
GROUP BY age_group, zip2, gender HAVING COUNT(DISTINCT person_id) < 10;
```

Groups below the limit: coarser, or away. The limit depends on who gets it: inside 5 to 10, published much more. And: if in a group **all** have the same value ("all 12 have diabetes"), size does not help.

## Traces

Places, searches, purchases, times of work: the series itself is the fingerprint. Few points with time are often enough to recognize somebody, without any name. Therefore: no series for each person given out. Sums by area and hour.

## Several exports

Each one harmless, together not. "Sum of all" and "sum of all except Ana". Write down what was given out to whom.

## In the warehouse

- Persons in an own area. All others see a view without them
- Masks by role: Snowflake masking policies, BigQuery policy tags, Databricks column masks
- Key instead of mail for joining
- Results of queries below N persons: not shown

## For tests

Invented with the same **shape**: long names, umlauts, empty, strange ones. Not copied and "made anonymous": something always remains, mostly in `comment`.

## For models and prompts

Take out before sending: names -> `[NAME_1]`, and put them back in the answer, at your place. What does the provider keep, for how long, where? See `output-guardrails`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

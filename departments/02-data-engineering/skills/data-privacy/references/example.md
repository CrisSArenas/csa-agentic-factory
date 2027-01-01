# Example: "anonymous" bicycle trips

*Made up. The arithmetic is real.*

## 1. The request

City rents bicycles, 41,000 customers. The university wants the trips of a year, for a study about cycle paths. "Names are out, so it is anonymous. Can you export it today?"

```
trip_id, customer_hash, start_time, start_lat, start_lon, end_time, end_lat, end_lon, birth_year, gender
```

2.6 million trips.

## 2. Is it?

`customer_hash` = simple hash of the customer number. Numbers run from 1 to 41,000. All calculated in under a second: number known, and who has the customer list, has everybody.

Without the hash then? Tried on the own data, with a yes, and with a colleague who agreed: "Ana starts on workdays at about 7:40 near her home, and goes to our office."

```sql
SELECT customer_hash, COUNT(*) FROM trips
WHERE start_hour = 7 AND start_cell = :near_home AND end_cell = :office GROUP BY customer_hash;
```

One hit. With it: all her trips of a year. Among others, every second Thursday to an address at which there is a clinic.

Ana looked at it, and said for a while nothing.

## 3. How many are unique?

Start and end rounded to 100 m, hour: the two most frequent trips of each person. Unique: 37,300 of 41,000 = **91%**.

With rounding to 500 m: 62%. To the district: 11%. Still 4,500 people.

So no rounding makes series of persons harmless.

## 4. What does the university need?

Asked. "How many bicycles go through which street at which hour, and how does it change when there is a new path?" No person needed. Nobody had asked.

## 5. Offer

| | |
|---|---|
| Content | Number of trips by section of road, hour, month, working day or weekend |
| No person | No hash, no age, no gender |
| Small ones | Fewer than 10 **persons** in a cell: shown as "below 10" |
| Start and end | Only by district and month |

```sql
SELECT section_id, month, hour, is_weekend,
       CASE WHEN COUNT(DISTINCT customer_id) < 10 THEN NULL ELSE COUNT(*) END AS trips
FROM trip_sections GROUP BY section_id, month, hour, is_weekend;
```

Cells with "below 10": 38% of the cells, but only 2.1% of the trips. Good for the study.

Trap: in a dead-end street with two houses, sums of months allow conclusions, by taking them from each other. Sections with fewer than 5 houses joined with the neighbor.

Gender and age wanted after all? As an own table by district and year. Not combined.

## 6. And at home?

The question "why do we have that at all?" came up by itself:

| Data | Needed for | Before | Now |
|---|---|---|---|
| Exact start and end | Disputes, lost bicycles | Forever, since 2018 | 60 days, then the nearest station |
| Connection trip and person | Invoice, complaint | Forever | 13 months, then cut |
| Birth year | "Statistics" | Required | Question "over 16?" |
| Gender | Nobody knew | Required | Gone |

11.4 million old trips cut from persons. All reports go on, except for one that nobody had opened since 2020.

## 7. After

Study has appeared, with a thank-you. Two years later, an account of an employee was stolen, with access to the trips. What was there: 60 days of exact places, instead of eight years.

## What to notice

- "Names are out" was tried out in ten minutes, and it was wrong.
- The receiver did not need persons. Ask first what for.
- A request from outside led to less data inside. That helped two years later.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

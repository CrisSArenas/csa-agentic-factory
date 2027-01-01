# The review after a case

## For which cases?

Severity 1 and 2. Everything where data were touched. Everything that happened a second time. And some near misses: nothing happened, by luck.

## Within five working days

Later, nobody remembers. An hour, those who were there, one person who leads and was **not** there.

## The document

```
Title, date, duration, who was affected, how many (numbers)
Found by:      alarm, customer, by chance
In two sentences: what happened

Times (UTC):   what was seen, what was thought, what was done
What helped:   also luck
What made it longer: each piece that cost minutes
Causes:        several. Not one
Tasks:         what, which kind, owner, date
```

## Not "why", but "how"

"Why did you delete this?" looks for a guilty person. Better:

- What did you see on the screen?
- What did you expect to happen?
- What made this step sensible at that moment?
- What would have had to be different, so that this would have been noticed or harmless?

Who is punished tells nothing next time. Then you lose the best source that you have. This does not count for intent. That is another matter, with other people.

## Several causes

One chain is always too simple. Ask in four directions:

| | Example |
|---|---|
| Why did it **happen**? | The change had a mistake |
| Why did nobody notice it **before**? | The test data had no such customer |
| Why did it do so **much** harm? | All regions at the same time |
| Why did it last so **long**? | The way back was not known |

The last two bring the best tasks. The next fault will have another beginning, and the same length.

## Tasks that help

| Strong | Weak |
|---|---|
| Make it impossible | "Be more careful" |
| A machine finds it | "Write into the wiki" |
| Smaller harm: in steps, by region, with limits | "Training" |
| Shorter: going back in one minute | "Talk with the team" |

Three good ones are better than fifteen. Each one: owner, date, in the **normal** list of work. Each month: how many are late? Above 20%: one release less, and do them.

## Share it

Everybody in the company may read it. The best ones are read aloud, once a month. Customers get a short, honest version, if they were hurt.

## Collect

Once a quarter, put all cases side by side: how found, which kind of cause, how long. A pattern says more than each single one: "9 of 14 after a release", "7 of 14 found by customers".

## Checked

Checked on 2027-01-01: [culture of reviews](https://sre.google/workbook/postmortem-culture/), [answering to incidents](https://sre.google/workbook/incident-response/), [notification within 72 hours](https://www.edpb.europa.eu/sme-data-protection-guide/data-breaches_en), [NIS2](https://digital-strategy.ec.europa.eu/en/policies/nis2-directive).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

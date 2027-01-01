---
name: data-privacy
description: "Protects personal and sensitive data in tables, pipelines, logs and tests. Use when data describes real people, money or health, or before sharing any dataset."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Data privacy

## When to use

- The data has names, emails, addresses, ids, locations, payments or health details.
- Data will be shared, exported or used to train a model.

## Steps

1. List each sensitive column, where it goes and who can see it.
2. Ask for each one: do we need it? The safest data is data you never stored.
3. Hide what is left. Mask it, replace it with a random id, or show only groups.
4. Give access by role, with the least that is needed. Log who reads sensitive tables.
5. Set how long it is kept, and delete it on time, also in copies and backups.
6. Make sure one person can be found and deleted everywhere.
7. Keep real data out of tests, logs, error reports and prompts.
8. Ask a legal expert which rules apply in your countries. This skill is not legal advice.

## Removing the name is not enough

Birth date, postcode and gender together can point to one person. Check how many people share each combination before you publish anything.

## Done when

- There is a list of sensitive columns with owner, reason and end date.
- A delete request was tried from start to end.
- No real personal data is in the test data.

## Common mistakes

- Simple hashing of emails or phone numbers. They can be guessed.
- Copying production to a laptop "just for a test".
- Forgetting exports, caches and search indexes.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

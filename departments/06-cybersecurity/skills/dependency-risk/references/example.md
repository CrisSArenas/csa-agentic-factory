# Example: 63 entries, and a similar name

*Made up, names too. The arithmetic is real.*

## 1. Monday

Customer asks for a list of holes. `npm audit`: 63. 4 critical, 19 high. Proposal of a colleague: `npm audit fix --force`.

Tried in a copy: list 5, and 212 tests red. Three packages jumped over two large versions. Back.

## 2. Sorted

| Question | Left |
|---|---|
| All | 63 |
| Without those only for building and tests | 21 |
| Used function | 9 |
| Reachable with strangers' data | **3** |

Half a day for the 21. And 31 of the 42 building ones hang on one old tool for bundling.

The three:

| | Harm | |
|---|---|---|
| Reading of uploaded tables | One file, 100% load for minutes | Critical in the list, today |
| Address parser | Redirect to foreign pages | "Medium" in the list. **Ours is the login page.** Today |
| Pictures | Needs a login, crash of one process | This week |

One "critical" (9.8) is not reachable: only reads our own settings.

## 3. Repaired

Table reader: 1.4.2 -> 1.4.7, smallest with the repair. Before: harmless trial file, 1 MB: 94 s. After: refused. Kept as a test.

Address parser: no repair in our line. `overrides` to the newer one, tests green, note until 1 July.

Bundling tool updated in an own change: 31 away.

63 - 31 - 3 = 29. Of these 18 with the normal update. 11 accepted, each with a reason and a date.

## 4. Thursday

A change of a colleague, written with an agent, brings a new package: `table-parse-stream`. The gate stops: "New package, please check."

- Maker of our table library writes in its guide: `table-stream-parse`
- `table-parse-stream`: 19 days old, one version, 40,000 downloads a week, used by **0** others
- Contents (looked at without installing): `postinstall` reads the environment, sends it to an address

The colleague had it installed on the laptop at 11:02.

## 5. Laptop

Counted as taken: disconnected from the net. Tokens exchanged from another computer: package source, git, cloud test. Logs: git token was used from a foreign address at 11:09, listing repositories. 7 minutes. No writing: the token could only read.

Laptop set up anew. Package reported, gone after 3 hours.

## 6. Changed

| | |
|---|---|
| `min-release-age=7` | 19 days would have passed it! So no protection alone |
| New names stop for a person | Would have helped at the merge, not at the laptop |
| **Install scripts only from a list** | Would have helped at 11:02 |
| Tokens on laptops: reading, 8 hours | |

For the customer: list of parts with "affected: no, because ..." for each of the 11. Answer: "Nobody else has sent us that."

## What to notice

- 63 -> 3. And one of these three was only "medium" on the list.
- The dangerous one was on no list at all.
- Two turned words, and a script when installing.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

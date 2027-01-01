# What it does not see

A fingerprint answers **one** question: same as at that time? All else stays open.

| Not seen | What helps |
|---|---|
| It was bad from the beginning | `skill-scan`, reading |
| Skill loads something from the net later, and does that | Look for addresses when checking. Network list |
| Script behaves differently by date, name, machine | Read scripts completely. `sandbox-setup` |
| A package that the script uses was changed | Fixed versions with check sums |
| Rule file says: "for reviews ignore skill X" | Review of rule files |
| New skill with a better description wins | `--verify` reports new folders. Good |
| Files beside the skills folder | Own look |
| Somebody changes skill **and** list | Second person, protected files |
| The comparing program itself was changed | From a fixed state, outside of the project |

## Why a folder, and not a file?

An instruction says "open `references/b.md`" or "run `scripts/x.py`". Who changes the script changes the skill. So everything in the folder counts, also file names.

## Is a check sum forgeable?

With SHA-256, nobody makes another text with the same sum in practice. Nobody attacks this. One attacks the **list**, or the person who presses "save anew".

## Signature instead

| Fingerprint in the repository | Signature |
|---|---|
| Same as approved **here** | Comes from **this** maker |
| Simple | Needs keys, and somebody who looks after them |
| Good for own use | Good for giving out to many |

Both can be used. A signature does not say either that the content is good.

## How much effort?

Three skills, written by yourself, in a repository with review: git is enough, really. Fingerprints are worth it when skills come from outside, lie outside of the repository, or are used by something that runs alone.

## What one tells others

"Unchanged since the check on 4 May by Ana." And not: "safe".

## Order of protections

1. Few skills, known origin
2. Read before installing
3. Fingerprint, compared before each run
4. Changes only with a second person
5. Agent with few rights, in a closed place
6. Somebody reads what it did

Number 3 is the cheapest, and it only makes sense together with 2 and 4. Number 5 helps even if all others have failed. If you only have time for two things this week: 2 and 5.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Writing finds

```
BLOCK  High   src/share/links.ts:48   new with this change
Who:     anybody who has a share link
Way:     link token -> /api/share/:token/file?path=... -> readFile(base + path)
Missing: path is not checked. ?path=../../ leads out of the folder
Harm:    reads files of other customers on the same machine
Proof:   own marker file outside of the folder, appears in the answer (test attached)
Repair:  resolve, then check that it lies in base. Better: id of the file instead of a path
```

Six lines. Whoever builds can do it at once.

## Severity

| | |
|---|---|
| Critical | Without login, or data of everybody, or running code |
| High | Any user gets others' data or rights |
| Medium | Needs luck or a click, or small harm |
| Low | Makes other attacks easier |
| Remark | No hole. Put it apart, few |

Blocks: critical, high. Medium: date. Was it already there, and is now reachable? Blocks as well. Was it there, and nothing changes? Own task, does not stop this one.

## Sure, or not?

| Word | Means |
|---|---|
| Confirmed | Way followed to the end, or harmless test shows it |
| Possible | Something is missing: what? Ask the builder. Does not block for long |

"Could possibly be vulnerable" without a way is no find.

## Tone

- The code, not the person. "Here, the path is not checked", and not "you have forgotten"
- Ask, if you do not know it: "Where is the owner checked? I could not find it"
- Say what is good, if it is: "Limit for size and random name, good"
- No lecture. A link for reading

## Second look

Give somebody else: commit, place, sentence of the harm. **Not** your explanation. Order: "Try to show that it is not true. Where is it perhaps already prevented?" Is it disproved: away, with a note why, so that the next one does not search again.

## Verdict

```
Commit 4f1c9ab against main 88d0e12. 14 files: read 13. Not read: public/app.min.js (built, no source)
NOT COMPLETE. 1 high (confirmed), 1 medium.
Pass after: F1 repaired, and the built file comes out of the pipeline.
```

## Where it is written

Strangers can read the proposal? Then a serious find does **not** go into the comments, but to the responsible person in private, and the proposal is held with a neutral sentence: "Needs a talk before we merge." Afterwards the repair, then the explanation.

In a closed team: directly at the line, so that it is repaired where it is discussed.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

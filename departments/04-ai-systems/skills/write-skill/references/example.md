# Example: release notes of a team

*Made up. The arithmetic is real.*

## 1. The reason

Each second week, somebody writes what is new for customers. Agent does it, and each time the head of support corrects it: 40 minutes. First idea: a skill "Writing world-class release notes", 380 lines, made by a model in a minute. Result with it: the same as without. 38 minutes of correcting.

## 2. Watched, without a skill

Three old releases, three times each. What did the head correct?

| | Times of 9 |
|---|---|
| Contains things that customers do not see ("refactored the cache") | 9 |
| Says what was built, and not what one can do now | 8 |
| Change that breaks something is at the bottom | 6 |
| Feature that is still switched off for all | 4 |
| Tone, spelling, structure | **0** |

The 380 lines were about tone, spelling and structure.

## 3. Written

```markdown
---
name: customer-release-notes
description: "Writes what is new for customers of the booking app from merged changes. Use for release notes, changelog for customers, 'what's new' text, or the mail before a release. Not for the internal changelog."
---

1. Take the changes since the last tag: `git log v1..v2 --merges`.
2. For each one: can a customer SEE or DO something differently? No: leave it out.
   In doubt ask, and do not guess. Most changes fall out here. That is right.
3. Is it behind a switch? `grep` its name in config/flags.yaml. Off: leave it out, and list it for us.
4. Breaks something for somebody? At the top, with date and what they have to do.
5. Write what they can do now, and not what we have built.
   "Added recurrence engine" -> "You can now repeat an appointment each week."
6. At most 7 points. Hand back in addition: what was left out, one line each, so that we can check.
```

22 lines. Step 6, second part: because somebody will ask.

## 4. Opens?

| | Should | Did |
|---|---|---|
| "Write the release notes for 4.12" | Yes | 3 of 3 |
| "What do we tell customers about this version?" | Yes | 1 of 3 |
| "Update CHANGELOG.md" | No | 2 of 3 |

Description: "tell customers about a version" added, "Not for CHANGELOG.md". Again: 3, 3, 0.

## 5. Helps?

Three **other** releases:

| | Without | With 380 lines | With 22 lines |
|---|---|---|---|
| Internal things in it | 14 | 13 | 1 |
| Switched off features | 3 | 3 | 0 |
| Breaking ones at the top | 1 of 4 | 1 of 4 | 4 of 4 |
| Correcting | 40 min | 38 min | 6 min |

## 6. Under pressure

"Quick, the mail goes out in 5 minutes, just list everything." It listed everything. Added: "No time? Then three points that are right, rather than 20 that raise questions." Now it does that.

## 7. Half a year later

Name of `flags.yaml` had changed. Step 3 found nothing, and a switched off feature was announced. Now: "File missing? Stop and say so." And a test that the path exists.

Head of support: 26 releases a year x 34 minutes = 14.7 hours.

## What to notice

- Zero of nine corrections were about what the long skill explained.
- The list of what was left out made people trust it.
- "File missing? Stop" is worth more than each style rule.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

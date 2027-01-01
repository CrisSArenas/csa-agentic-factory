# Example: private notes

A small app with one security bug. It shows the path from finding to proof with the `security-audit`, `verify-finding` and `prove-patch` skills.

## The finding

```
Title:       Any user can read another user's note
Status:      confirmed
Severity:    high
Where:       notes.py, read_note_old
Attacker:    Any logged-in user
Path:        The note id comes from the request and goes straight into the query
Missing:     A check that the note belongs to this user
Proof:       test_notes.py, test_old_version_has_the_bug
Against:     Looked for a check in the caller and in the database. There is none
Fix:         Ask for the note by id and owner together
```

## The fix

The query now asks for `id` **and** `owner`. A note of someone else gives the same answer as a note that does not exist, so nobody can find out which ids are used.

## The proof

```
python examples/private-notes/test_notes.py
```

| Step | Result |
|---|---|
| Old code, attacker reads the note | The bug is visible |
| New code, attacker reads the note | Refused |
| New code, owner reads the note | Still works |
| Similar place: delete | Had the same bug, and is fixed too |

## What to notice

- The ids can be guessed, but that is not the bug. The missing owner check is.
- `variant-hunt` found the same mistake in deleting.
- The test stays, so the bug cannot come back quietly.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

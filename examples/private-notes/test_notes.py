# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import unittest

import notes


class PrivateNotes(unittest.TestCase):
    def setUp(self):
        self.db = notes.connect()
        self.addCleanup(self.db.close)
        self.note = notes.add_note(self.db, "ana", "my private note")

    def test_old_version_has_the_bug(self):
        self.assertEqual(notes.read_note_old(self.db, "ben", self.note), "my private note")
        self.assertTrue(notes.delete_note_old(self.db, "ben", self.note))

    def test_other_user_cannot_read(self):
        self.assertIsNone(notes.read_note(self.db, "ben", self.note))

    def test_other_user_cannot_delete(self):
        self.assertFalse(notes.delete_note(self.db, "ben", self.note))
        self.assertEqual(notes.read_note(self.db, "ana", self.note), "my private note")

    def test_owner_can_still_read_and_delete(self):
        self.assertEqual(notes.read_note(self.db, "ana", self.note), "my private note")
        self.assertTrue(notes.delete_note(self.db, "ana", self.note))

    def test_foreign_note_looks_like_no_note(self):
        self.assertEqual(notes.read_note(self.db, "ben", self.note), notes.read_note(self.db, "ben", 999))


if __name__ == "__main__":
    unittest.main()

# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
"""A small notes store. The functions that end in _old contain a security bug on purpose."""
import sqlite3


def connect():
    db = sqlite3.connect(":memory:")
    db.execute("create table notes (id integer primary key, owner text not null, text text not null)")
    return db


def add_note(db, user, text):
    return db.execute("insert into notes (owner, text) values (?, ?)", (user, text)).lastrowid


def read_note_old(db, user, note_id):
    """BUG: nobody checks that the note belongs to this user."""
    row = db.execute("select text from notes where id = ?", (note_id,)).fetchone()
    return row[0] if row else None


def delete_note_old(db, user, note_id):
    """BUG: the same mistake in another place."""
    return db.execute("delete from notes where id = ?", (note_id,)).rowcount == 1


def read_note(db, user, note_id):
    """Someone else's note looks exactly like a note that does not exist."""
    row = db.execute("select text from notes where id = ? and owner = ?", (note_id, user)).fetchone()
    return row[0] if row else None


def delete_note(db, user, note_id):
    return db.execute("delete from notes where id = ? and owner = ?", (note_id, user)).rowcount == 1

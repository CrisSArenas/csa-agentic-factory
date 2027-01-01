# Kinds and places

## Ask first: can it be looked up?

If yes, it does not belong into memory. Stock, state of a ticket, content of a file, calendar: each of these is right in its system, and wrong in a copy. Remember the **way**: "Stock stands in the tool `stock`, and not in the Excel file."

## Kinds

| Kind | Example | Changed by | Ends |
|---|---|---|---|
| Rule | "Releases only until Thursday" | The responsible person | On change |
| Decision | "PostgreSQL instead of Mongo, because ..." | Decision log | New decision |
| Wish | "Window seat, no early flights" | The person | On change |
| Fact about a thing | "Hotel X has no lift" | Anybody with a source | Check on ... |
| Experience | "`build` fails without `NODE_OPTIONS`" | Agent, after it has happened | When repaired |
| Story | "On 4 May we rebooked Ana" | The system | Better: in the system |

Treat them apart. A wish overrides a rule of the house? Say which wins.

## Where?

| | Good | Limit |
|---|---|---|
| Text files with an index | Everybody can read, change, compare. Git | Some hundred |
| Table | Filter by user, kind, date. Rights | Meaning is not found |
| Table plus vectors | Finds by meaning | Finds similar, and not right. Needs care |
| Graph | Connections between things | Much work. Seldom needed |
| Ready product | Quick | Who decides what is remembered? Where does it lie? |

Begin with files or a table. Change when you have measured that finding is the problem.

```sql
CREATE TABLE memories (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  owner TEXT NOT NULL,                -- user, or project
  kind TEXT NOT NULL CHECK (kind IN ('wish','fact','experience')),
  text TEXT NOT NULL CHECK (length(text) <= 400),
  why TEXT, source TEXT NOT NULL,     -- 'user said', 'tool x', 'page y'
  trusted BOOLEAN NOT NULL DEFAULT false,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  check_on DATE, last_used_at TIMESTAMPTZ, replaced_by BIGINT REFERENCES memories
);
```

Plus a rule in the database that each request only sees its `owner` (row level security).

## For whom?

| Scope | Danger |
|---|---|
| One person | Privacy |
| Project, team | One wrong note hits all. Changes are looked at, like code |
| All customers | Something of A appears at B. Only with things that are public anyway |

## Between agents

A helper does not write into long memory. It hands facts back, and **one** place decides. Otherwise ten helpers write the same thing in ten ways.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

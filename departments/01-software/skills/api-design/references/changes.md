# Changing without breaking

## Safe, and not safe

| Safe | Breaks somebody |
|---|---|
| New call | Call away |
| New optional input | New input that is a must |
| New field in the answer | Field away, renamed, other kind |
| Accept more | Accept less, stricter check |
| New error code for a **new** case | Other code for an old case |
| | New value in a list of values, if callers know only the old ones |
| | Other default, other order, other limit |
| | Same field, other meaning. The worst: nobody notices it |

On paper, a new field is safe. In truth, somebody has a program that refuses unknown fields. So write from the first day: "New fields and new values can come. Ignore what you do not know."

## Renaming, in three phases

1. New field beside the old one. Both filled
2. Callers go over. Count who still uses the old one
3. Old one away, after the announced time

## Versions

| | |
|---|---|
| In the address: `/v1/` | Simple, visible. New number seldom: every few years |
| By date in the header | Each customer stays at the day on which they began. More work inside |
| None | Inside, if all are released together |

Better than a new version: not breaking. Version 2 means that you care for both, for years.

## Ending something

1. Who uses it? By key, last 30 days. Without this number, no date
2. Write to them, personally, with what to do instead, and an example
3. Headers `Deprecation` and `Sunset`, page in the documentation
4. At least 6 to 12 months for outsiders
5. Some hours **off on purpose**, announced, in the middle. Who has read nothing notices it now, and not on the last day
6. Off. With 410 and a text that says where to go

## Check by machine

Compare the description of the present state with the one of the change, in each pull request: `oasdiff` (OpenAPI), `buf breaking` (gRPC), `graphql-inspector`. Red if it breaks something. And contract tests with the real expectations of important users.

## It has happened

Somebody is broken. Take it back first, then talk. Not: "It was in the documentation." They rely on what they **see**. Afterwards: what had the check not noticed?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

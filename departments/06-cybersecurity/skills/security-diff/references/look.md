# What to look for

## Red lines

| Gone | Ask |
|---|---|
| `if (!user.can(...))` | Where does it stand now? On **each** way? |
| Limit, time limit | On purpose? |
| `escape`, `sanitize`, parameters | What does it instead? |
| `catch` became wider | Is a refusal now a yes? |
| Log line for an important action | |
| Test | Why? |
| `required`, type, `unique` | Who relied on it? |

Show moved lines: `git diff --color-moved=dimmed-zebra`. What is then still red is really gone.

## Small signs, large effect

| In the difference | May mean |
|---|---|
| `==` instead of `===`, `\|\|` instead of `&&`, `!` | Turned round |
| `null` allowed | No owner = everybody? |
| `public`, `*`, `0.0.0.0`, `777`, `any` | |
| `verify=False`, `rejectUnauthorized: false`, `-k` | Check of the certificate is off |
| `debug = true`, `NODE_ENV` | Error texts for everybody |
| Default value changed | For all old callers |
| `await` missing in front of a check | Check is a promise, always true |
| New `return` at the top | Jumps over something |
| Regex changed | Anchors `^`, `$` still there? |
| Name with letters from another alphabet | |

## By place

- **Login, session**: old session after change of password, second factor can be left out, address to go back to afterwards
- **Rights**: new way without a check, check by id from the request, list, export, search, count, mail
- **Input**: query, page, command, path, address, template, reading objects, size
- **Files**: name, kind by contents, place, who may load it
- **Money**: price from the browser, negative, rounding, twice
- **Packages**: new name, `dependency-risk`. In the lock file: address of the source, check sum changed with the **same** version
- **Pipeline**: started by whom, rights, text in commands, `pipeline-audit`
- **Migration**: rights, default for old rows (`is_admin DEFAULT true`)
- **AI**: new tool, text of strangers in the prompt, output as HTML, rule files changed
- **Infrastructure**: open doors, public storage, rights with `*`

## Follow one way

Take the most dangerous new entrance, and go on foot: request -> check of form -> login -> right -> query -> answer -> log. At each station: what if the value is missing, foreign, large, comes twice?

## If you only have ten minutes

Red lines, list of routes without login, settings of rights, new packages, pipeline files. In this order. And then say that it was ten minutes.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

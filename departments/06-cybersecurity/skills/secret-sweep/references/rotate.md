# Exchanging

## Without standstill

If the service allows **two** valid ones:

1. Make the new one, with fewer rights than the old one
2. Put it where it is needed: all programs, all environments
3. Check: who still uses the old one? "Last used" at the service
4. Nobody for a day: deactivate. Wait a day
5. Delete

If only one is allowed: short pause, announced. Or a second user with the same rights.

If strangers have it: no waiting. Deactivate first, standstill accepted.

## What hangs on it?

| Kind | Look at |
|---|---|
| Password of a database | Connections that are open remain. All copies, jobs, tools of colleagues |
| Key for signing (sessions, tokens) | Everybody is logged out, or accept two for some time: new one signs, both are checked |
| Key for encrypting data | **Do not delete**: otherwise data are lost. New one for new data, rewrite the old ones, then |
| Webhook | Both sides. Often two are possible |
| SSH key | `authorized_keys` on all machines |
| Key in an app on phones | Old versions stop. This key should never have been there |
| Root password, second factor | Two people, paper in the safe |

Check after each one: log in with the **old** one: refused? Output into the report.

## History

Only after exchanging, and only if: it becomes public, or something else is in there (data of persons, foreign code).

1. All proposals merged or closed, tell everybody
2. Copy of the repository into a closed place
3. `git filter-repo --invert-paths --path secrets.env`, or `--replace-text list.txt`
4. Push all, with force. Needs a yes
5. Everybody fetches anew. **Old copies must not be pushed again**
6. Ask the provider to remove old views. Forks keep theirs

For becoming public often simpler: a new repository with one first commit. History is lost, and with it each surprise.

## Where to?

| | |
|---|---|
| Program in the cloud | Identity of the machine or service. No key at all |
| Otherwise | Secret store, fetched when starting, changed without a new version |
| Pipeline | OIDC. Otherwise secrets of the environment |
| Laptop | Manager, short-lived login. `.env` only with worthless test values |
| Encrypted in the repository (SOPS) | Possible. Then the one key for it counts |

Variables of the environment are better than files in the code, and not secret: each program started from it can read them, and errors print them.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

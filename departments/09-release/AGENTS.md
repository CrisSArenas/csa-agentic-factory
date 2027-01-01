# Rules for releases

## Who does what

| Need | Agent |
|---|---|
| Go or no-go | `release-lead` |
| Checks and builds | `ci-engineer` |
| Docs | `docs-writer` |
| A live problem | `incident-responder` |

## Normal order

`ci-setup` (once) -> `ship` -> `rollout` (if risky) -> `observability` -> `docs-sync`

When it breaks: `incident`

## Rules

1. Nobody releases without the owner's approval.
2. Know the way back before you go forward.
3. Run the checks on exactly what you will release.
4. A release is finished when the real system was checked.
5. In an incident, limit the damage first and find the cause later.
6. Secrets come from a secret store, never from a file.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Scope for a security test

The owner of the system fills this in. An agent must never fill in the permission.
Check it with: `factory gate --scope SCOPE.md --target ADDRESS`

authorization: no
authorized_by: <name and role of the owner>
environment: test
production_approved_by:
expires: 2000-01-01
contact: <who to call if something breaks>

allowed_hosts:
- localhost

denied_hosts:
- login.example.com

## Notes for the owner

- `authorization` must be `yes`, and the person named must have the right to say it.
- `environment` is local, test, staging or production. Production also needs `production_approved_by`.
- `expires` is the last day of the test, such as 2027-01-31.
- One host for each line. `*.test.example.com` allows everything below that name.

## Limits

- Forbidden: deleting data, overloading, real accounts, password lists, social tricks
- Highest speed: *requests per second*
- Test accounts: *where to find them. No passwords in this file*
- How to stop: *stop signal*

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

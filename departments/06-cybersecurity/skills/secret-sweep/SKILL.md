---
name: secret-sweep
description: "Finds leaked secrets, replaces them and stops new ones. Use before publishing a repository, after a leak, or as a regular check."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Secret sweep

## When to use

- Before code becomes public.
- A key was committed, logged or pasted somewhere.

## Steps

1. Run `factory gate`. It scans the files in your project.
2. Scan the git history with a tool made for that, such as Gitleaks or TruffleHog.
3. Check logs, build output, containers and notebooks.
4. For each real secret: **replace it first**. Deleting it from the code does not make it safe.
5. Look at the logs of that service for use you do not recognize.
6. Move the new secret to a secret store or an environment variable.
7. Clean the history only if the owner agrees, because it changes everyone's copy.
8. Turn on automatic scanning before each commit and in the build.

## Order matters

```
1. replace   2. check for misuse   3. remove   4. prevent
```

## Done when

- Every old key no longer works. The owner confirmed it.
- No secret value appears in the report.

## Common mistakes

- Rewriting history and leaving the key active.
- Treating a private repository as a safe place for keys.
- Ignoring test keys that turn out to work.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

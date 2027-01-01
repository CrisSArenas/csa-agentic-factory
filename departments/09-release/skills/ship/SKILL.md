---
name: ship
description: "Takes finished work to a pull request or release with proof, approval and a way back. Use when a change is done and should be merged, published or deployed."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Ship

## When to use

- The work is finished, and the owner wants it out.

## Steps

1. Check the state: right branch, nothing forgotten, up to date with the main branch.
2. Run all the checks now. Old results do not count.
3. Read the full difference once more. Look for debug output, secrets and extra files.
4. Make sure the needed reviews are there. Risky changes need `security-diff`.
5. Write the pull request in the format below.
6. Ask for approval before you merge, publish or deploy.
7. After the release, check the real system, not only the green build.
8. Update the docs and the changelog.

## Pull request

```
What:    what changes for the user, in one or two sentences
Why:     the problem it solves
Proof:   commands and results, screenshots
Risk:    what could go wrong, and how to go back
Look at: where the reviewer should look first
```

## Done when

- The owner approved it, and the real system was checked.
- The way back is known.

## Common mistakes

- "Small change, no need to test."
- Mixing three topics in one pull request.
- Releasing on Friday evening with nobody there.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

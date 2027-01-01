# Release

Checked on 2027-01-01: [npm trusted publishing](https://docs.npmjs.com/trusted-publishers), [PyPI trusted publishing](https://docs.pypi.org/trusted-publishers/), [SLSA](https://slsa.dev/spec/).

## Without stored keys

The pipeline proves who it is (OIDC), and gets a key for some minutes.

```yaml
release:
  needs: [test, build]
  environment: production            # with approval, only from main
  permissions: { id-token: write, contents: read }
```

At the cloud: who may take this role? **Exactly**:

```json
"StringEquals": {
  "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
  "token.actions.githubusercontent.com:sub": "repo:firm/shop:environment:production"
}
```

| Written | May |
|---|---|
| `repo:firm/*` | Each repository of the company, also the trial of the trainee |
| `repo:firm/shop:*` | Each branch, also a proposal from an own branch |
| `repo:firm/shop:environment:production` | Only after approval |

## Packages

npm and PyPI: give them repository and name of the workflow, then they need no token. Old tokens **delete** afterwards, otherwise nothing is won. Two people for publishing, second factor.

## Environment

- Approval by somebody who has not written the change
- Only from the protected branch or tag
- Secrets of production only here, and not at the repository

## Protected branch

Proposals, one look by another person, checks must be green, no force, holds for administrators too. And tags: who can put `v1.2.3` on something else?

## Build once

What was tested is what is released: one artifact with its check sum, passed on. Not "build again for production".

## Proof of origin

Statement signed by the pipeline: this artifact, from this commit, by this workflow. Useful only if somebody **checks** it: before the rollout, `gh attestation verify`, `cosign verify`. Otherwise it is decoration.

## Who can go around it?

- Can somebody push directly into production, with an own account?
- Can an administrator switch off the protection, and would anybody notice?
- Can a workflow approve a proposal itself?
- Is there an old deploy key in the settings?

Write down all ways into production. Mostly there are three, and one was known.

## Trial

In a test repository with the same settings, and a role that can do nothing:

| Trial | Expected |
|---|---|
| Workflow on an own branch asks for the key | Refused |
| The same with `environment: production`, without approval | Waits |
| Tag `v9.9.9` set by somebody without the right | Refused |
| Proposal changes `.github/workflows/release.yml` | Second person demanded |
| Administrator pushes directly to the main branch | Refused |

Five minutes each. Repeat after each change of settings, because nobody sees settings in a difference.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

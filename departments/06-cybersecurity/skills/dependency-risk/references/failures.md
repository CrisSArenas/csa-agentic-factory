# When it is not simple

## There is no repair

1. Can we avoid the function? Switch it off, other setting
2. Put something in front: limit for size, check of form
3. Force a newer part below it: `overrides` (npm), `resolutions` (Yarn), `[patch]` (Cargo), constraints (pip). Test, note with an end date
4. Replace the package
5. Own copy with the repair. Then it belongs to you. Offer it to the maker

## "Package X was taken over"

Do not update, do not install, until it is clear.

| Time | Do |
|---|---|
| Minutes | Do we have it, in which version? All lock files, images, caches, laptops: `grep -rn "\"NAME\"" --include=package-lock.json .` |
| | Stop pipelines that install |
| Hour | Did the bad version run? When, where? Installing is enough |
| | Everything that was within reach there counts as taken: keys of the pipeline, tokens for publishing, `~/.npmrc`, cloud. Exchange, from a clean machine |
| Day | Fix the good version, empty caches, build images anew. What did it change? `security-incident` |

Removing the package alone does not help: the keys are gone.

## Cannot be updated

Three large versions behind, everything breaks. Cut it: first to the last one of the own line (often has the repair), then one large step after the other. Which package holds it? `npm explain NAME`.

## Abandoned

No maker any more. Is it small? Take over the code, with license. Is it at a dangerous place (login, files, pictures)? Replace it, planned.

## Update breaks it

Back to the lock file of yesterday. Read changes for the versions **in between**. Was it a patch version? That also happens. One at a time, then one knows which.

## Everything automatically?

Automatic proposals: yes. Automatic merging: only for patch versions, only after the waiting time, only with good tests, and never for packages around login and money.

## The model wrote the import

Code from an agent imports `fastapi-auth-helper`. Does it exist? Ask before installing. In the pipeline: a new package name is a stop for a person.

## Ten years, 1,400 packages

Nobody can check them all. Begin where it pays:

1. Remove unused ones (`depcheck`, `knip`, `deptry`, `cargo machete`). Often a tenth
2. Those with install scripts: list, usually below 15
3. Those that handle strangers' data: login, files, pictures, templates, archives
4. Those with one maker, and used in the middle of everything
5. From today on: each **new** one is checked

After a quarter, the dangerous part is known, and the rest gets smaller by itself.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

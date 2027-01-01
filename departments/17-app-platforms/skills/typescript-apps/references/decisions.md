# TypeScript decisions

## Versions

State of 2027-01-01. Look at the pages.

| | Now | Know |
|---|---|---|
| TypeScript | 7.1. Since 7.0 (July 2026) the compiler is written in Go: about ten times faster | 6.0 was the last one of the old kind, and a bridge: what it reports as outdated is **gone** in 7. So go over 6 |
| Node.js | 26 and 24 are LTS. 22 ends on 30 April 2027 | Even numbers for production |

Tools that use the compiler from inside (own transformers, some lint plugins) need a version that fits to 7. Look at them **before** the upgrade.

## Does TypeScript have to be built at all?

Node runs `.ts` files directly (stable since 24.12), by leaving out the types. It checks **nothing**. Conditions: no `enum`, no parameter properties, no path aliases, imports with the ending `.ts`. The setting `erasableSyntaxOnly` watches that.

| Case | |
|---|---|
| Script, small service | Directly with Node, `tsc --noEmit` in the pipeline |
| Service in a container | Directly, or bundled for a quicker start |
| Library for others | Built, with `.d.ts` |
| Browser | Vite or the framework |

## ESM or CommonJS?

New: ESM (`"type": "module"`). Old programs: leave them, as long as nothing forces you. Newer Node can also load most ESM packages with `require`. Libraries: ESM only is fine today, if your users have Node 22 or newer.

## Which package for what?

| Need | First |
|---|---|
| HTTP | Hono or Fastify. Express for old ones |
| Checks | Zod, Valibot, ArkType. One for all |
| Tests | `node:test` or Vitest |
| Database | Drizzle, Kysely, Prisma. Or plain SQL with types |
| Dates | `Temporal`, where it exists, otherwise `date-fns` |
| HTTP calls | The built-in `fetch` |
| Lint and format | ESLint with `typescript-eslint` (rules with types), or Biome or Oxlint for speed |

Before each new one: can Node do it by itself today? `.env` files, watching, tests, arguments, globs, SQLite: partly yes.

## One repository for several packages?

From two things that share code: workspaces of `pnpm` or `npm`. With TypeScript project references, so that only what has changed is checked. Turborepo or Nx when building takes minutes. Rule: packages have a clear entrance (`exports`), and nobody reaches inside.

## How strict with an old project?

| Step | |
|---|---|
| 1 | `strict: true`, and all errors counted, by rule |
| 2 | A list of files that are allowed to have errors. New ones are not |
| 3 | The border first: there live the real mistakes |
| 4 | `strictNullChecks` has the most value, `noImplicitAny` the most work |
| 5 | The number may only fall. The pipeline compares |

## Packages and safety

Attacks on npm are daily life. So: lock file, `npm ci`, no install scripts by default (`ignore-scripts`, or the allow list of `pnpm`), a waiting time of some days for new versions, few dependencies, releases with OIDC and provenance. See `dependency-risk`.

## Checked

Checked on 2027-01-01: [TypeScript news](https://devblogs.microsoft.com/typescript/), [7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/), [6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/), [settings](https://www.typescriptlang.org/tsconfig/), [Node versions](https://nodejs.org/en/about/previous-releases), [TypeScript in Node](https://nodejs.org/api/typescript.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

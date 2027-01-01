---
name: typescript-apps
description: "Builds and repairs TypeScript and Node.js applications: strict settings, types that tell the truth, checks at the border, modules, async errors, memory, packages, monorepos and moving to new versions. Use for tsconfig questions, 'any' everywhere, type errors nobody understands, ESM and CommonJS trouble, unhandled rejections, a Node server that hangs or leaks, slow type checks, or upgrading TypeScript or Node."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# TypeScript applications

Types are a promise that is gone when the program runs. Inside of your code they are excellent. At the border, where data come from the network, the disk or the user, they are only a hope. So: strict inside, **checked** at the border, and as few lies (`as`, `any`, `!`) as possible in between.

## When to use

- A new or old TypeScript or Node project
- Type errors, `any`, settings, modules
- A server that hangs, leaks, or ends without a message
- Upgrade of TypeScript, Node, packages
- For React and pages use `react-apps`. For the form of an API use `api-design`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, type check, tests, lint | New packages, upgrades over a main version |
| Small repairs with a test | Changing the module system, publishing |

Packages are foreign code with your rights. Look at age, maker, number of dependencies, install scripts. Lock file always in git, and `npm ci` in the pipeline.

## Steps

### 1. Look at the ground

`node -v`, `engines`, `packageManager`, lock file, `tsconfig`, `"type"` in `package.json`, `scripts`. Run check and tests **before** you change anything. How many errors are there already?

### 2. Settings

`strict` is the beginning. These find real mistakes in addition:

```jsonc
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,
    "verbatimModuleSyntax": true,
    "erasableSyntaxOnly": true,
    "isolatedModules": true,
    "module": "nodenext",
    "target": "es2024",
    "types": ["node"],
    "noEmit": true
  }
}
```

For a program in the browser with a bundler: `"module": "esnext"`, `"moduleResolution": "bundler"`. An old project: one setting after the other, and not all at once.

### 3. Border

Everything from outside is `unknown` until it was checked: body, query, headers, environment, answers of other services, `JSON.parse`, messages, the database if others write to it.

```ts
const Order = z.object({ id: z.string().uuid(), amount: z.number().int().positive(), currency: z.enum(["EUR", "USD"]) });
type Order = z.infer<typeof Order>;

const order = Order.parse(await request.json());   // from here on, the type is true
```

Environment: checked **once** at the start. If something is missing, the program does not start.

### 4. Types that forbid the wrong thing

```ts
type Payment =
  | { state: "open" }
  | { state: "paid"; paidAt: Date }
  | { state: "failed"; reason: string };
```

Not: one type with five optional fields. And at the end of a `switch`: `payment satisfies never`, so that a new state is a type error.

### 5. Async

Each promise is awaited, returned, or given to somebody who handles errors. Lint rule `no-floating-promises`. Several at once with `Promise.all`, many with a limit. Each call to the outside has an end: `AbortSignal.timeout(3000)`.

### 6. Errors

Expected ones (not found, no money) are a **result**, unexpected ones are thrown. `catch (error)` is `unknown`. Pass the cause on: `new Error("could not load order", { cause: error })`. Never an empty `catch`.

### 7. A server that ends well

`SIGTERM`: take no new ones, finish the open ones, close the database, end. Nothing heavy on the one thread: large JSON, encryption, pictures go into a worker.

### 8. Prove it

```
npx tsc --noEmit && npx eslint . && node --test
```

And once started, with a real request.

## Done when

- Type check, lint and tests are green, with the strict settings
- Nothing from outside gets in without a check
- New `any`, `as` and `!`: none, or each with a reason in the same line
- The program ends on `SIGTERM` in time

## Common mistakes

- `as Order` behind `JSON.parse`.
- `// @ts-ignore` instead of `@ts-expect-error`. The second one tells you when it is no longer needed.
- `enum`. Objects with `as const` are simpler, and need no building.
- Types for 200 lines that save one cast.
- `forEach(async ...)`. Nobody waits.
- Dates as text, and then compared.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Versions, building or not, modules, monorepo, tools |
| [references/failures.md](references/failures.md) | Messages and what they mean, server faults |
| [references/example.md](references/example.md) | 1,140 type errors, without a rewrite |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

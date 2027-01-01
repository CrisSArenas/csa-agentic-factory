# TypeScript and Node failures: sign, cause, repair

## A. Type errors

Read from the **bottom**: the last line says what really does not fit.

| Message | Means | Repair |
|---|---|---|
| `Object is possibly 'undefined'` | It is right | Handle the case. Not `!` |
| `Type 'string' is not assignable to type '"a" \| "b"'` | The type was widened | `as const`, or `satisfies` |
| `Property 'x' does not exist on type 'A \| B'` | Not yet decided which | `if ("x" in v)`, or a field `kind` |
| `Argument of type 'X' is not assignable to parameter of type 'never'` | An empty list without a type, or a case that cannot happen | `const list: Item[] = []` |
| `Type instantiation is excessively deep` | Types too clever | Simplify. Name parts in between |
| `Cannot find module ... or its corresponding type declarations` | Path, `exports` of the package, missing `@types` | `tsc --traceResolution` |
| Works in the editor, not in the pipeline | Other version | Editor: "use workspace version" |

`satisfies` checks without losing the exact type. `as` switches the check **off**.

## B. Modules

| Message | Cause |
|---|---|
| `ERR_MODULE_NOT_FOUND` with a path without ending | ESM wants the complete name: `./a.js` (or `./a.ts` without building) |
| `require is not defined` | File is ESM. `import`, or `createRequire` |
| `Cannot use import statement outside a module` | `"type": "module"` is missing |
| `x.default is not a function` | CommonJS in ESM. `import x from`, or `import * as` |
| Class twice, `instanceof` is false | The package is there twice: `npm ls NAME` |
| Circle: something is `undefined` at the start | Two files need each other. Take the common part out |

## C. The server

| Sign | Look at |
|---|---|
| Ends with `unhandledRejection` | A promise without `await`. The place is in the message, with `--enable-source-maps` |
| Hangs, processor 100% | Loop or a pattern (`(a+)+`). `node --cpu-prof`, or the inspector |
| Hangs, processor 0% | Waits without an end. `AbortSignal.timeout` |
| All are slow when one sends a large file | One thread. Streams, worker |
| Memory rises | `--heapsnapshot-signal=SIGUSR2`, two pictures, compare. Mostly: a `Map` as a cache without an end, listeners, timers |
| `heap out of memory` | Everything read at once. Streams. Then `--max-old-space-size` |
| `EADDRINUSE` | The old one still runs |
| `ECONNRESET` now and then | The other side closed a resting connection. Patience must be shorter than theirs, repeat for reading |
| Ends not on `SIGTERM` | Started by `npm start`: signals do not arrive. Start `node` directly |

## D. Async mistakes

- `await` in a loop: one after the other. On purpose? Otherwise `Promise.all`.
- `Promise.all` with 10,000: connections are used up. Limit (`p-limit`), or groups.
- One fails, the others go on and nobody sees their errors: `Promise.allSettled`.
- `return promise` in `try`: the `catch` does not catch. `return await promise`.
- Two requests change the same variable between two `await`. One thread does not protect.

## E. Numbers, dates, text

`0.1 + 0.2`: money as whole cents. Ids above 2^53 from JSON are changed: as text. `new Date("2026-05-04")` is UTC, `new Date("2026-05-04T00:00")` is local. `sort()` without a function sorts numbers as text. `"ß".toUpperCase()` is longer than before.

## F. Slow check

`tsc --extendedDiagnostics`: how many files? Mostly `node_modules` or built files are in it (`include`, `exclude`), or one giant type. `--generateTrace`. With version 7 it is often no subject anymore.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

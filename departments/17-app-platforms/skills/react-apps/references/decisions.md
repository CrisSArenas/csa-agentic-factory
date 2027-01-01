# React decisions

## Versions

State of 2027-01-01.

| | Now | Know |
|---|---|---|
| React | 19.3 | 18 gets almost nothing new. Since 2026, the project belongs to the React Foundation |
| React Compiler | Stable | Remembers by itself. Needs code that follows the rules. Lint shows where not |
| Next.js | 16. Version 15 ends on 31 January 2027 | `middleware` is now called `proxy`. Turbopack is the normal builder. New programs begin with Cache Components |

Security fixes at once, others each month, main versions each quarter with a plan.

## Which framework?

| You have | Take |
|---|---|
| A program behind a login, an API exists | Vite + React + a router. Simple, files on any web space |
| Public pages, search engines, mixed data | Next.js, or React Router as a framework, TanStack Start |
| Mostly text | Astro, with islands of React |
| One island in an old page | React, only for this place |

Server components bring: less JavaScript, data near. And cost: two worlds, caches, a server. For a tool for 40 employees, it is mostly not worth it.

## Cache in Next.js

With Cache Components (the newer way): **nothing** is kept, unless you say it with `"use cache"`. Then `cacheLife` (how long) and `cacheTag`, and `updateTag` or `revalidateTag` after a change. What depends on the visitor stays outside, in `<Suspense>`.

The older way keeps some things by itself. Look which one your project has (`cacheComponents` in the settings), before you follow an instruction from the net. Most of them describe the other one.

Rule for both: a table for each route, as in `edge-platforms`.

## State library?

Mostly none is missing. First count what is **really** shared after server data, address and forms are gone. Mostly three things. For them, context or a store with 20 lines.

## Styles

What the project has. New: Tailwind, or CSS modules. Libraries that calculate styles while running do not fit well to server components. Ready parts without looks for difficult things (dialog, menu, combobox): Radix, Base UI, React Aria. Building a good combobox by yourself takes weeks.

## Which tests?

| | |
|---|---|
| Logic without a screen | Normal tests. Take it out of the components |
| Component | Testing Library: role and text, not classes |
| Important ways (login, buying) | Playwright, 5 to 15 |
| Pictures of components | Few, for shared parts |

Server components that are async: with Playwright.

## Upgrading

1. Read the list of changes, and run the **codemod** of the project
2. First the last version of the old line: it warns
3. One thing for each pull request: React, framework, compiler, caches
4. Before and after: size, time, errors in the console, the important ways

## Checked

Checked on 2027-01-01: [React versions](https://react.dev/versions), [React news](https://react.dev/blog), [compiler](https://react.dev/learn/react-compiler/introduction), [server components](https://react.dev/reference/rsc/server-components), [the hole of December 2025](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components), [caching in Next.js](https://nextjs.org/docs/app/getting-started/caching), [data safety in Next.js](https://nextjs.org/docs/app/guides/data-security), [upgrades of Next.js](https://nextjs.org/docs/app/guides/upgrading).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

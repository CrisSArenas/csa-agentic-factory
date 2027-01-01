---
name: react-apps
description: "Builds and repairs React and Next.js applications: where state lives, effects, server and client components, data loading, caching, forms, lists, speed, hydration errors, security of server functions and upgrades. Use for useEffect loops, components that render too often, hydration mismatch, stale data, slow pages, 'use client' questions, React Compiler, or moving between React or Next.js versions."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# React applications

A component is a function: state in, picture out. Almost all trouble comes from two habits: storing things that could be **calculated**, and using effects for things that are no effects. If you remove these two, most React code gets half as long and twice as calm.

## When to use

- Building or repairing React or Next.js
- Endless loops, flickering, old data, hydration errors
- Slow typing, large lists, large packages
- Server components, server functions, caches
- For colors and layout use `frontend`. For types and Node use `typescript-apps`. For phones use `cross-platform-apps`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, building, tests, trying in the browser | New packages, upgrade of a main version |
| | Changes at login, payment, caches for all |

**Server functions (`"use server"`) are public doors.** Anybody can call them, with any input. Each one checks login, rights and input by itself. And keep React and Next.js current: in December 2025, a hole let strangers run code on servers with server components.

## Steps

### 1. Version and kind

`package.json`: React, framework, compiler on? Next.js with App Router or Pages? This decides half of the answers.

### 2. Where does the state live?

| State | Place |
|---|---|
| Can be calculated from something else | **Nowhere.** Calculate it while rendering |
| Filter, page, open tab | Address (URL) |
| Data of the server | Server component, or a library for it (TanStack Query, SWR). Not `useState` |
| Form | The form itself |
| One component | `useState` |
| Some neighbors | One higher |
| Far away, seldom changed (language, theme, user) | Context |
| Far away, often changed | Small store (Zustand, Jotai) |

### 3. Is it really an effect?

An effect connects with something **outside** of React: a connection, a map, a title. Not for: calculating, reacting to a click, setting state after state. Table in [failures](references/failures.md).

### 4. Server or client component?

Server by default: data, secrets, large libraries stay there. Client only for: clicks, state, browser. Put `"use client"` as **low** as possible: the button, and not the page.

### 5. Data

Load where it is needed, on the server, at the same time and not one after the other. Loading, empty, error, and "no right": four states, and each one is drawn. Ask for only the needed fields: what is given to a client component is **readable** for the user.

### 6. Forms

Actions with `useActionState`: works also before JavaScript is there, and shows errors. Check on the server always, in the browser for comfort. Button off while it is sending, and the server bears a double one.

### 7. Lists

`key` is the id of the thing, never the position. More than some hundred lines: only draw the visible ones.

### 8. Quick?

Measure first: Profiler in the React tools, and `performance` for the page. The React Compiler takes away most of `useMemo` and `useCallback`. Write them by hand only if it is not on, or a measurement demands it.

### 9. Prove it

Tests from the view of the user (Testing Library, Playwright): click, see. Once in the browser: console empty, keyboard only, slow network. See `browser-check`.

## Done when

- Console without errors and warnings
- All four states were seen
- Each server function has a check for login, rights, input, with a test that refuses
- No new effect without a system outside

## Common mistakes

- `useEffect` with `setState` inside, to calculate a sum.
- `"use client"` at the top of the page.
- The complete user with the hash of the password given to a button.
- `key={index}` in a list that can be sorted.
- A store for everything, on the first day.
- Waterfall: load user, then orders, then details.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Loop, flicker, hydration, old data, slow |
| [references/decisions.md](references/decisions.md) | Framework, versions, state, styles, caches |
| [references/example.md](references/example.md) | A search field that jumped |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

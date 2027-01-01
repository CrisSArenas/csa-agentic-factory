# React failures: sign, cause, repair

## A. Effects

| You have | Instead |
|---|---|
| Effect that calculates a value from props or state | `const total = items.reduce(...)` while rendering |
| Effect that clears state when a prop changes | `key={userId}` at the component |
| Effect that sends something after a click | In the handler of the click |
| Chain: effect sets A, effect sees A and sets B | One handler, or a reducer |
| Effect that loads data | Server component, or a library. By hand: with `AbortController`, otherwise the older answer wins |
| Effect with a subscription | Right. With a clean-up. Or `useSyncExternalStore` |

**Endless loop:** the effect changes something in its own list. Or an object or function in the list is **new** each time. Move it inside, take only the needed values, or let the compiler do it.

Twice in development: on purpose. It shows a missing clean-up.

## B. Hydration

"Text content does not match": server and browser have drawn different things.

| Cause | Repair |
|---|---|
| `Date.now()`, `Math.random()`, local time, language | Give the value from the server, or show it only after mounting |
| `typeof window !== "undefined"` while rendering | `useSyncExternalStore` with a server value |
| Wrong HTML: `<p>` in `<p>`, `<div>` in `<p>` | Right HTML |
| A browser extension | Look in a private window |
| Data has changed in between | Same source for both |

`suppressHydrationWarning` only for one single text such as a clock.

## C. Old or strange data

- State was copied from a prop: `useState(props.name)` takes it **once**. Use the prop, or a `key`.
- An old value in a timer or listener: it remembers the time at which it was made. `setCount(c => c + 1)`.
- Wrong line keeps the typed text after sorting: `key={index}`.
- After saving, the old thing is shown: cache. `updateTag`, or `invalidateQueries`.
- State was changed and not replaced: `list.push(x)`. Nothing happens. `[...list, x]`.
- Somebody else's data: `"use cache"` around something with a login. At once: off. `security-incident`.

## D. Slow

| Sign | Cause | Repair |
|---|---|---|
| Typing is sticky | The complete page is drawn with each letter | State lower, `useDeferredValue`, draw only the visible |
| All are drawn when the context changes | One large context | Split it, or a store |
| The first visit is slow | Large package. Look at it with the analyzer | `"use client"` lower, load later (`lazy`), other library |
| Data come one after the other | Waterfall | At the same time, or one question |
| The page jumps | Pictures without size, things that come late | Sizes, placeholder with the same height |

Profiler: "Why did this render?" First number, then repair.

## E. Server components and functions

| Message | Means |
|---|---|
| `useState only works in a Client Component` | `"use client"` in this small file |
| `Functions cannot be passed directly to Client Components` | Only things that can be written as data, or a server function |
| `Only plain objects ...` | Classes, `Date` in a wrong place, database objects. Make a simple object with the needed fields |
| A secret is in the browser package | Was imported by a client file. `import "server-only"` at the top of the file |
| `cookies()` makes the complete route live | Deeper, in `<Suspense>` |

Server functions: check login, right **to this record**, form of the input. And return only what is needed. Test them with `curl`, without the page.

## F. After an upgrade

Ref as a prop, `forwardRef` not needed, types are stricter, old libraries complain about `peerDependencies`. Don't use `--force`. Look for a newer version or a replacement. If a library is dead since 18: now is the time.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

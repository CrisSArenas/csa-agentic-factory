# Little code

## The ladder

Before writing, go down, and stop at the first step that does it:

1. Is it needed at all?
2. Does the project have it already?
3. Can the language do it?
4. Can the platform do it: database, browser, cloud? A unique index is better than a check in the code. `<input type="date">` is better than a calendar
5. Does a package that is **already** there do it?
6. Ten lines of your own
7. A new package
8. Something larger

## Later, and not now

| Tempting | Instead |
|---|---|
| "We could also allow other currencies" | One currency. The day that the second one comes, one knows how |
| Settings for everything | A constant, with a name |
| Interface, factory, strategy for one case | The case |
| Generic function with six parameters | Two simple ones |
| Cache "because it is quicker" | Measure |
| Try-again logic around everything | Where it fails, and may be repeated |

Third time the same? **Now** put it together. Two similar things are not yet one.

## Readable

- Names from the world of the user. `unpaidInvoices`, and not `filteredData2`
- Errors and special cases first, then `return`. So the main way stands at the left
- A function does one thing on one level
- Comments say **why**: "The partner sends the price as text, since 2019"
- No cleverness that one must explain

## The change itself

| | |
|---|---|
| Size | Up to about 300 lines that one must really read |
| Larger? | Cut: first prepare (moving, without new behavior), then the new thing |
| Formatting | Never mixed in. Own commit |
| Generated things | Apart, and marked |
| Beside the way | Board |

## Typical for generated code

Look for it in your own result, and delete:

- Checks for things that cannot happen
- `try` around everything, with a log line, and then it goes on
- A file `utils` with functions of which one is used
- README, example and "summary" that nobody ordered
- Old and new way side by side, "for compatibility"
- Comments for the reader of the chat: `// new function as requested`
- Three names for the same thing

## A test

Explain the change in two sentences. If you need "and also" three times, there are three changes in it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

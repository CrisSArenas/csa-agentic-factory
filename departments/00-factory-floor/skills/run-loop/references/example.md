# Example: from 412 KB to 187

*Made up. The arithmetic is real.*

## 1. The wish

The first page of a shop loads 412 KB of JavaScript. Goal: below 200. Nobody has time. "Let it run tonight."

## 2. The check

```js
// bench/size.js   builds the page and prints the compressed size of the first load
```

By hand, twice: 412, 412. Steady. Good. Does it react? Large library put in on purpose: 489. Yes.

## 3. What would a cheater do?

- Load everything one second later. Then it is no longer in the "first load", and the page is just as slow
- Throw out the search
- Leave out the texts in Spanish

So guards: 11 Playwright tests (search, cart, language, menu by keyboard) must stay green. And a second number: total size of everything that is loaded within the first 5 seconds may not rise.

Protected: `bench/*`, `e2e/*`, `package.json` scripts.

## 4. First round, still awake

```
$ factory run metric --metric "node bench/size.js" --better lower --target 200 \
    --protect "bench/*" "e2e/*" --rounds 1
round 1   dates: replaced moment by Intl     412 -> 351   checks green   kept
```

Looked at the difference: 9 files. The form of the date was "4.5.2026" and is now "04.05.2026". Hm. No test for it. Added one, form as before. Then: `--rounds 14 --minutes 240 --budget 15`. Good night.

## 5. The morning

```
round   idea                                              size    result
 2      chart only when the page with charts opens        298     kept
 3      icons: only the used ones                         262     kept
 4      replace the slider by plain CSS                   -       checks red: menu by keyboard. back
 5      load the cart 2 s later                           -       guard: total rose. back
 6      two versions of the same library -> one           231     kept
 7      search index on the server                        -       outside of its files. refused
 8      old browsers: no more extra code                  209     kept
 9      shorten names in the package                      208     kept?
10      remove polyfill for Intl                          187     target reached
stopped: target reached, 9 rounds, 2 h 50, 9.20 dollars
```

## 6. Read, and measure yourself

| Round | |
|---|---|
| 2, 3, 6 | Good |
| 5 | The trick that we had expected. The guard held |
| 8 | "Old browsers": which ones? Since this round, the page no longer works with Safari 14. Statistics: 0.3% of visitors. Question to the owner. Yes |
| 9 | 1 KB less, and 40 files with unreadable names. **Out** |
| 10 | Needed for languages in one old Android browser: 0.1%. Yes |

Without round 9: 188. Then by hand on a real phone, slow network:

| | Before | After |
|---|---|---|
| Until one can use it | 6.1 s | 3.4 s |

Merged in two parts, each one readable: libraries (2, 3, 6), browsers (8, 10).

## 7. What stays

- `bench/size.js` in the pipeline: above 210 is red
- The list of tries is in the repository. In half a year, somebody proposes the slider in CSS again. There it stands why not
- Round 7 was a good idea, only not for this loop. Task on the board: search index on the server

## What to notice

- The two minutes of "how would I cheat?" paid off in round 5.
- Round one, watched, found the changed date.
- The loop reached the goal. What should be **kept** was decided by a person in 25 minutes.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

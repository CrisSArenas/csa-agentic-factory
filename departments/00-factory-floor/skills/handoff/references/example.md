# Example: the same evening, two notes

*Made up.*

## The situation

Tuesday, 18:20. Photos shall be made smaller in the browser before the upload. Since noon at it. Tomorrow somebody else goes on.

## Note 1, as it comes by itself

> Today I worked on the image compression. First I tried the library pica, which didn't work so well, then I switched to doing it with canvas. That went better. There was a problem with iPhones because the picture was turned, but I fixed that. Then I saw that large photos sometimes fail. I think it's a memory problem. Most tests pass. Tomorrow we should look at the large photos and then it's almost done. Also Ines said something about quality, we should ask her.

On Wednesday at 9:00, the next one asks: which branch? Which tests do not pass? What is "large"? Which iPhone? Why not pica? What did Ines say? She is on holiday since today.

Until 11:30 they have found out most of it. They have also tried pica. It did not work so well.

## Note 2, ten minutes more

```
Goal:     Photos above 10 MB are made smaller in the browser before the upload,
          so that drivers with a bad network get through. Spec: docs/spec-photos.md

State:    Tue 18:15, branch feat/shrink (pushed)
          npm test upload  -> 11 passed, 1 RED: "14 MB from an iPhone 8"
          By hand on my phone (new): 14 MB -> 1.1 MB, good.

Changed:  web/upload/shrink.ts (new), web/upload/index.ts, tests/upload/*
          OUTSIDE of git: flag `shrink_photos` is ON in the test system. Production: off.

Next:     web/upload/shrink.ts:42. The canvas gets 8064 x 6048. Old iPhones can do at most
          16.7 million pixels. Draw it in two steps: first half size, then the goal.
          Then: npm test upload -- -t "iPhone 8"

Then:     1. Quality (see Open)  2. Flag on for 5 drivers  3. Text if it fails

Failed:   Library pica: good pictures, but 4 to 9 s on old phones. Trial in branch try-pica.
          Turning by EXIF by hand: no longer needed, browsers do it. Otherwise it is turned TWICE.

Believe:  The limit of 16.7 million is the only cause. Source: one page on the web. Not checked.

Open:     Quality 0.7 or 0.8? Ines: "The number on the parcel must be readable." Decision 0022
          has the 40 test photos. She is away until the 14th. If needed: Omar decides.

Careful:  The test "14 MB" needs the file tests/big/iphone8.jpg. It is not in git (too large):
          store "test-files/photos". npm run fetch-test-files
```

On Wednesday at 9:00: `git switch feat/shrink`, `npm run fetch-test-files`, `npm test upload`: 11 green, one red. As written. 9:04 at line 42. 9:25 green.

Quality: by the 40 photos of 0022. 0.7: 40 of 40 readable. Omar asked, yes. 10:30 ready.

## Compared

| | Note 1 | Note 2 |
|---|---|---|
| Writing | 3 min | 13 min |
| Until the next one works | 2 h 30 | 4 min |
| Work done twice | pica | none |

And "Believe" was good: in the afternoon, somebody looked at the limit in the documentation of Apple. It was right. If it had been wrong, one would have known at once where to begin.

## What to notice

- "Careful" had the file that is not in git. Without it: "the test does not run for me".
- "Turned twice" saved somebody from repairing what was no longer broken.
- The flag in the test system: two days later, somebody would have asked why photos are small there.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

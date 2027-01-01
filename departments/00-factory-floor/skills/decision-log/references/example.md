# Example: a limit that was nearly "repaired"

*Made up. The arithmetic is real.*

## 1. March

Photos of parcels at the door are uploaded by drivers. The program refuses photos above 2,000 pixels, and makes them smaller first. Entry:

```
0022  Photos are stored with at most 2,000 pixels (long side)

Date: 2026-03-18    Decided by: Ines
Why:   The insurance needs to read the number on the parcel. Tried with 40 photos:
       1,200 px: readable in 31.  2,000 px: 40.  4,000 px: 40.
       Size: 2,000 px = 0.6 MB.  4,000 px = 2.4 MB.  9,000 photos a day.
Not chosen:
       Original size: "one never knows". 9,000 x 2.4 MB x 365 = 7.9 TB a year,
       and drivers in the country had uploads that broke off in 22%.
Price: One cannot enlarge later.
Look again if: the insurance asks for more, or labels get smaller.
```

And in the code: `MAX_PIXELS = 2000  // decision 0022: insurance, drivers with a bad network`

It took six minutes.

## 2. September

A new colleague, Joel, gets the task: "Customers complain that photos are blurred." He finds the 2,000. His first thought: "Somebody was stingy. Storage costs nothing today. I take the original."

He sees the line in the code, and reads 0022.

Now he knows: 2,000 is enough for reading a label. So the blur does **not** come from there. He looks at ten photos of the complaints: 800 pixels! Where from? The page for customers asks for a small version "for the list", and shows it large.

Repair: page asks for the large one when one clicks. Eleven lines.

Without the entry: original size. Blur stays (the page still takes the small one). In the country, 22% break off again. That would have been noticed after two weeks, as "the upload is broken again", and somebody else would have searched.

## 3. December

The insurance has new rules: now a second number must be readable, half as large. This is exactly "look again if". Joel tries 40 photos:

| Pixels | Readable | Size |
|---|---|---|
| 2,000 | 29 | 0.6 MB |
| 2,600 | 39 | 1.0 |
| 3,000 | 40 | 1.3 |

```
0035  Photos are stored with at most 2,600 pixels. Replaces 0022.

Why:   New rule of the insurance from 1 January: second number, half the size.
       39 of 40 readable. The 40th was wet.
       9,000 x 1.0 MB x 365 = 3.3 TB a year. New upload in pieces: break-offs 2%.
Not chosen: 3,000 px: one more readable, 30% larger.
Price: old photos stay at 2,000. For cases before January that is allowed.
Look again if: wet labels become a topic.
```

In 0022 one line is added: "Replaced by 0035."

30 minutes, because the way of trying stood in the old one. He only had to repeat it.

## 4. What was not written down

In May, somebody had switched off uploads on Sundays. Why? Nobody knows it anymore. In October, somebody asks. Three people search for two hours. Result: "probably because of maintenance". Is it still needed? Nobody dares to switch it on. It is still off.

```
6 minutes for 0022.   2 hours x 3 people for the Sunday, and no answer.
```

## What to notice

- The entry did not say "don't touch". It said what the number is good for.
- It led to the right place, because it excluded the wrong one.
- "Look again if" came true, and then changing it was easy.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

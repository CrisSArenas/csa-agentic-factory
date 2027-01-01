# Example: parking fees

*Made up. The arithmetic is real.*

## The rule, as it was ordered

> "First half hour free. Then 2 euros for each hour that has begun. At most 15 euros a day."

Sounds clear. List of behaviors:

1. 20 minutes: 0
2. 45 minutes: 2
3. 1 h 45: 4? Or 6? Hm
4. Very long: 15
5. Exactly 30 minutes
6. Over midnight
7. End before the beginning

Number 3 already shows: does the free half hour count into the first hour? Asked: "Free is free. After that it starts to count." So 1 h 45 = 75 paid minutes = 2 hours begun = 4.

**Before one line of code was written, the rule is clearer.**

## Round 1

```ts
test("the first half hour is free", () => expect(fee({ minutes: 20 })).toBe(0));
```

Red: `fee is not defined`. Then the silliest code: `return 0`. Green.

## Round 2

```ts
test("after that, each begun hour costs 2 euros", () => expect(fee({ minutes: 45 })).toBe(2_00));
```

Red: expected 200, got 0. The right reason.

```ts
if (minutes <= 30) return 0;
return Math.ceil((minutes - 30) / 60) * 2_00;
```

Green. 1 h 45: written as a test, is **green at once**. Careful: never seen red! Turned the code for a moment (`floor` instead of `ceil`): red. Good, it can. Back.

## Round 3: at most 15

300 minutes: 270 paid = 5 hours = 10. 600 minutes: 570 = 10 hours = 20 -> 15. Red (2000), then `Math.min(..., 15_00)`. Green.

## Round 4: edge

Exactly 30 minutes. `<=` or `<`? With `<=`: 0. With `<`: `ceil(0) = 0`, also 0. So it does not matter here. 31 minutes: 2. Test for both.

## Round 5: several days

> "At most 15 euros **a day**."

26 hours from Monday 10:00 to Tuesday 12:00. What is a day? From midnight, or 24 hours? Asked. Long silence. "Since 1998 we calculate by 24 hours from driving in. I think." Looked at three old tickets: yes.

26 h: first 24 h: 15. Then 2 h: **is the half hour free again**? By the old tickets: no. So 15 + 4 = 19.

```ts
test("after 24 hours a new day begins, without a new free half hour",
  () => expect(fee({ minutes: 26 * 60 })).toBe(19_00));
```

Red: 1500. Code:

```ts
export function fee({ minutes }: { minutes: number }): number {
  if (minutes < 0) throw new RangeError("leaves before arriving");
  const DAY = 24 * 60, MAX = 15_00;
  const days = Math.floor(minutes / DAY);
  const rest = minutes - days * DAY;
  const free = days === 0 ? 30 : 0;
  const hours = Math.ceil(Math.max(0, rest - free) / 60);
  return days * MAX + Math.min(hours * 2_00, MAX);
}
```

Green, all nine.

## Trying the tests

Turned one line after the other:

| Changed | Red? |
|---|---|
| `30` to `29` | Yes |
| `ceil` to `round` | Yes |
| `days === 0` taken out | Yes |
| `MAX` at the end taken out | Yes |
| `floor(minutes / DAY)` to `minutes > DAY ? 1 : 0` | **No!** |

Three days were missing. 73 h: 3 x 15 + 2 = 47. Test added. Now red with the wrong line.

## What came out?

| | |
|---|---|
| Time | 50 minutes |
| Lines of code | 9 |
| Tests | 10 |
| Questions that nobody had asked | 3. Each one would have been a fault at the barrier |

The old machine, by the way, charged 21 for 26 hours. It gave the free time **and** counted one hour too much. Since 1998.

## What to notice

- Three questions came from writing expected values, and not from thinking.
- A test that was green at once was made red on purpose.
- The turned lines found a missing test that 100% coverage would not have shown.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

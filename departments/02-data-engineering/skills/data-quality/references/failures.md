# When checks do not help

## Too many alerts

30 a day, nobody looks. Count a month:

| For each check | Do |
|---|---|
| Red, and somebody did something | Keep |
| Red, and it was fine | Limit by weekday, holiday, season |
| Red always in the same way | Repair the cause, or agree that it is so |
| Never red | Break it on purpose. Does it work? Then fine |
| One cause, 40 alerts | Group: if the source is missing, be silent about the children |

Goal: each alert is opened. Then only is it an alert.

## The fault came through

Which of the six questions would have seen it? Mostly the sixth: compare with the source. Or the **meaning** had changed. Add exactly one check, and not ten.

## It is red, and now?

1. Real, or does the check err? Look at ten rows
2. How long, which days, which tables behind?
3. Who has already seen it? Put a sign on it, before you repair
4. Source, load, calculation? Look at each layer, where does it begin?
5. Stop it or let it through, with a note. Decided by the owner of the number, and not by you
6. Repair, calculate anew (`backfill`), take away the sign, tell them

## "We always stop"

Then reports are missing on four days a month because of one postcode. Stop only if wrong is worse than late. Bad rows aside, if they are few: `rejected`, and a limit: above 1%, stop.

## "We never stop"

Warnings are forgotten at 9:05. What touches money and orders, stops.

## Learning limits

Programs that find "anomalies" by themselves: good for amounts of rows, bad for meaning. They get used to slow changes. If a share falls by 1% each week, it is normal for them. So once a quarter compare with a year before.

## Repaired in the wrong place

`CASE WHEN country = 'Spian' THEN 'Spain'` in 14 reports. Repair at the source, and if that is not possible, in **one** place: the clean layer.

## Empty, zero, unknown

0 sales because closed, or because the file is missing? Different things need different values. `NULL` and `0` are not the same. In sums, both look alike.

## Models eat it silently

A model for predictions gives an answer, even if a column is suddenly empty. Check the inputs in production against those of the training, each day: share of empty, middle, kinds.

## Nobody owns it

"Data quality is the matter of the data team." They can **show** it. Only the one who types it in can make it right. Show each department its own list, kindly, with what it costs them.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

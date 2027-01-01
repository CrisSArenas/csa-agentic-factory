# Example: three days, two agents, one crash

*Made up. The commands are those of the tool.*

## Monday, 10:00

A small shop for plants. Goal: "Customers see when their parcel comes."

```
$ factory board
T-01  open     Ask the carrier for the state        backend-builder    src/carrier/**     npm test carrier
T-02  open     Store the state, each 2 hours        backend-builder    src/jobs/**        npm test jobs       needs T-01
T-03  open     Line "arrives on ..." in the order   frontend-builder   web/orders/**      npm test orders     needs T-01
T-04  open     Text for the help                    docs-writer        docs/**            "Ines has read it"
```

`factory board next --by a1` gives T-01. `next --by a2`: T-02 and T-03 wait, so T-04. Nobody had to think about it.

## 11:30

a1 notices: the carrier has two kinds of answers, for letters and for parcels.

```
$ factory board note T-01 "Letters have no day, only 'sent'. Field arrives_on can be empty."
$ factory board add "Letters: show 'sent', without a day" --agent frontend-builder --needs T-01 --files "web/orders/**" --check "npm test orders"
T-05
```

Two lines. Without the note, a2 would have noticed it on Tuesday, when the page shows "arrives on Invalid Date".

`factory board done T-01`: the check runs. **Red.** One test for letters is missing in the list of expected answers. Five minutes, again, green. Done.

## 15:10, crash

The computer restarts because of an update. a2 was in the middle of T-03. Everything in the chat is gone.

New session:

```
$ factory board
T-01  done     npm test carrier passed, Mon 11:52
T-02  claimed  a1, 14:20
T-03  claimed  a2, 13:05    note: "Line is there. Missing: state 'delivered', test for it"
T-04  done     Ines has read it, Mon 12:40
T-05  open     needs T-01
```

"Missing: state 'delivered', test for it." That is the complete handover. Ten minutes later it goes on, in the same copy.

## Tuesday

T-02 does not work: the carrier refuses after 100 questions each hour. There are 340 parcels.

```
$ factory board stuck T-02 --why "Limit 100/hour, we need 340 each 2 hours = 170. Ask the carrier for more, or only parcels that are on the way?"
```

The reason contains the calculation **and** a way out. The owner reads it between two meetings: "Only those on the way." How many is that? 120. In two hours 200 are possible. Good.

```
$ factory board decide "Only parcels on the way are asked" --why "Limit of 100 an hour. On the way are about 120, asked each 2 hours."
$ factory board reopen T-02
```

## Wednesday, 11:00

All done. Looked at with the owner:

```
$ factory board log | tail
Wed 10:41  T-05  done      npm test orders passed
Wed 10:12  T-02  done      npm test jobs passed
Tue 16:30  T-03  done      npm test orders passed
Tue 14:02  decide          Only parcels on the way are asked
Tue 11:20  T-02  stuck     Limit 100/hour ...
```

"Why do we only ask for those on the way?" asks a new colleague in autumn. It stands there. With the calculation.

## What was not on the board?

On Tuesday, a1 had "quickly" made the logo in the mail larger. Nobody knew it. On Wednesday, the mail looked broken in one program. 40 minutes of searching, until somebody asked. Since then: what is not on the board is not done. Also not quickly.

## What to notice

- One note and one new task saved the wrong date.
- The crash cost ten minutes.
- "Stuck" with a calculation got an answer in one sentence.
- The only trouble came from the only thing that did not stand there.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

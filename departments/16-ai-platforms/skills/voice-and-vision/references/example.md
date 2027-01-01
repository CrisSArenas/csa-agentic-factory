# Example: a telephone robot for a dentist

*Made up. The arithmetic is real.*

## 1. The wish

Three dentists, one reception. 140 calls a day, 45 of them nobody answers. "The robot shall do everything."

## 2. What are the calls about?

Two weeks with tally marks:

| | Share |
|---|---|
| New appointment | 34% |
| Move or cancel | 31% |
| Pain, today | 12% |
| Recipe, bill, other | 23% |

Chosen: only "move or cancel", and only when nobody answers after 20 seconds. Pain: always to a person, at night to the emergency number.

What must be right? Date of birth and name (who is it?), which appointment, which new one. What does a mistake cost? A wrongly cancelled appointment: 180, and a patient with a swollen face in front of the door.

## 3. Chain, and not live model

Because each step must be checked, and the calendar is the truth. The text model never cancels. It fills in `{person, appointment, wish}`, and the code does it.

First version, on the **real** telephone line:

| Step | ms, half of the calls | p95 |
|---|---|---|
| End of the sentence (silence 800) | 800 | 800 |
| Text | 130 | 300 |
| Model | 620 | 1,400 |
| First sound | 210 | 380 |
| Line | 120 | 200 |
| **Together** | 1,880 | (measured) 2,900 |

Almost two seconds. In the test, 6 of 20 people said "hello? are you there?".

| Change | Half of the calls |
|---|---|
| End by meaning (about 300), for dates of birth still 900 | 1,380 |
| Smaller model, answers of at most 20 words, cache | 1,030 |
| Speaking begins after the first half sentence | 890 |
| All in the same region | 830 |

p95: 1,350.

## 4. 100 calls by 25 people

Employees, parents, somebody with a strong dialect, one from the car.

| Field | Right | |
|---|---|---|
| Date of birth | 88 | Repeated by the robot: 98 |
| Name | 79 | **Not needed:** date of birth and telephone number of the call find 94% |
| Which appointment | 97 | Mostly there is only one |
| New one | 95 | |

With people over 70: date of birth 74. They say "the third of the fourth forty-nine". Examples in the prompt, and a list of test sentences: 90.

Nothing is cancelled without this sentence: "So I cancel Tuesday, the 12th, at ten. Right?" and a clear yes. "Hm" is no yes.

## 5. Notice and law

"This is the digital assistant of the practice. The call is written down to handle your wish, and deleted after 7 days. Say 'person' at any time." Nobody is recorded as sound, only text. Text with health data: contract with each supplier, in the EU, checked by somebody who may do that. Two suppliers fell out, because they wanted to keep the sound for 30 days.

## 6. After two months

| | |
|---|---|
| Calls by the robot | 38 a day |
| Finished alone | 61% |
| "Person" or not understood | 27%. They get a call back, with a note |
| Hung up | 12% (before: 45 calls each day without any answer) |
| Wrongly cancelled | 1. It was the twin brother: same date of birth, same telephone |
| Cost | 0.19 for a call |

Since the twins: if two people fit, it asks for the first name.

The reception said something that nobody had measured: "It is quieter in the room."

## What to notice

- 31% of the calls, and not "everything".
- The pause was the largest mistake, and the waiting for silence was the largest part of it.
- The name was difficult, and it was not needed.
- The mistake came from life (twins), and not from the technology.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

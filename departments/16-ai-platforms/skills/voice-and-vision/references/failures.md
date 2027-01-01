# Voice and vision failures: sign, cause, proof, repair

## Voice

| Sign | Cause | Repair |
|---|---|---|
| Long pause before each answer | Measure each step. Mostly the waiting for the end of the sentence, or a tool | Meaning instead of silence, do things at the same time |
| It cuts people off | Silence limit too short | Longer for numbers and addresses |
| It goes on talking when interrupted | Sound already sent lies in a buffer | Empty the buffer on the device, and shorten the history |
| It interrupts itself | It hears its own voice | Echo cancelling, headphones in the test |
| It answers to the television | Noise counts as speech | Higher limit, better detection, a key for talking |
| Names and numbers wrong | Line, unknown words | List of words, spelling, keys, repeating |
| Changes the language in the middle | One foreign word | Fix the language, or ask |
| Speaks `**` and "https colon slash" | The text was written for the eye | Rules for the ear, filter before speaking |
| Says "I have booked it", and it has not | Speaks before the tool is ready | Say it only after the result |
| Sentences in the minutes that nobody has said | Silence or music | Cut out silence, compare with the sound |
| Good in test, bad on the phone | 16 kHz in test, 8 kHz on the line | Test on the real way |

## Pictures

| Sign | Cause | Repair |
|---|---|---|
| A value that is not on the paper | Guessed from other fields, or from knowledge | `null` allowed, place beside it, compare with OCR |
| 8 and 3, 1 and 7 exchanged | Too small | Cut out, larger |
| Column moved by one | Table | Line by line, sums |
| Only page 1 is right | Too much at once | Each page alone |
| Counts wrongly | It estimates | Detection model, or count in parts |
| "No damage", and there is a scratch | The question suggests it, picture too small | "Describe the surface by parts", then decide. Examples of bad ones |
| Different answer each time | At the limit of what can be seen | Two times asked, different -> a person |
| Works for German invoices, not for Polish | Only tested with one kind | Number by country, more examples |
| Sudden fall since Monday | New phone app compresses stronger | Look at the size and quality of incoming pictures as a number |

## Both

- **Cost**: minutes of sound and large pictures add up. Silence costs too at some live services. Cost for each finished case, and not for the minute.
- **Consent**: the notice comes before the first recorded second. Who says no must get another way.
- **Storing**: recordings are personal data. Delete after days, and not after years. In logs and traces too.
- **Attack**: somebody plays a voice, holds up a paper with orders, sends a changed IBAN. Money and rights never depend on voice or picture alone.
- **People**: who checks 200 papers a day clicks yes after an hour. Show only the doubtful fields, large, with the part of the picture.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

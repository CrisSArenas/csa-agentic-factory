# Voice

## The time budget of a chain

| Step | Good | Look at |
|---|---|---|
| Noticing that the sentence is over | 200 to 500 ms | Largest single part! |
| Last piece of text | 50 to 150 ms | Listening must run **while** speaking (streaming) |
| First words of the text model | 200 to 500 ms | Small model, low effort, cache, short answers |
| First sound | 100 to 250 ms | Begin after the first half sentence |
| Ways, telephone | 50 to 200 ms | All in the same region |
| **Together** | 600 to 1,600 ms | |

(Rough values.) Do things at the same time: look for the customer while they still speak. And for slow tools: say something honest, "One moment, I am looking". No artificial "hmm".

## Turns

- **Silence** of 500 ms as the end: simple. Cuts people who think. "My number is 4 7 ..." (pause) "... 1 1".
- **Meaning**: a small model decides if the sentence sounds finished. Better. Most live services offer both.
- For numbers and addresses: wait longer. Switch it over for this question.
- Interrupting: stop the sound at once, throw away what was not yet spoken, and **shorten the history** to what was heard. Otherwise, the model believes that it has said something.
- Echo: it hears itself, and interrupts itself. Echo cancelling in browser and phone.

## Telephone

8 kHz, lossy, delays. Listen with a model that was made for it. Letters: P, B, T, D sound alike: "B as in Berta". Keys (DTMF) for numbers are no step back. Plan for: answering machine, waiting loop, somebody puts it on loudspeaker.

## Writing for the ear

- One question at a time. At most two sentences.
- No lists, brackets, links. "Three times, the earliest is Tuesday at ten."
- Numbers: "fourteen euros ninety". Give the speaking model finished text, or test how it reads `14.90`.
- Repeat what is important: date, name, number.
- Own names: a list with the pronunciation.

## Transcribing (not live)

Long recordings in pieces at silence, and not at the second. Who spoke? (diarization) makes mistakes when two speak at once. Names and terms of the trade as a list. **During silence, some models invent sentences**: cut out silence, and check for parts that repeat.

Word error rate (WER) says how many words are wrong. But "not" counts as much as "uh". So measure your fields too.

## Browser and server

Browser: WebRTC, with a short token that **your** server makes. Server to server, telephone: WebSocket or SIP. The long key never goes into the browser.

## Checked

Checked on 2027-01-01: [ways for voice agents at OpenAI](https://developers.openai.com/api/docs/guides/voice-agents), [realtime](https://developers.openai.com/api/docs/guides/realtime), [Gemini Live](https://ai.google.dev/gemini-api/docs/live). Models for voice change quickly: several older ones of OpenAI end in January and February 2027, see the [list of retirements](https://developers.openai.com/api/docs/deprecations).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

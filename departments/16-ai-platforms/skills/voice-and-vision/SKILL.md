---
name: voice-and-vision
description: "Builds products that listen, speak, read documents and understand pictures: speech to text, text to speech, live voice agents, telephone bots, OCR, invoices, photos and screenshots, with latency, accuracy, cost and consent. Use for voice assistants, call transcription, turn detection, interruptions, reading PDFs or scans, extracting tables, counting or checking things in images, or choosing between a chain and a realtime model."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Voice and vision

With text, a mistake is a wrong word. With a voice, a **pause** of two seconds is a mistake too, and with a picture, the model is often sure of something that it has not seen. So measure two other things here: how quick is the answer really, and how often is something invented that was not in the picture.

## When to use

- Talking programs, telephone, dictation, minutes of meetings
- Reading invoices, forms, scans, tables
- Photos: what is it, is it damaged, how many?
- "It talks over me", "it takes too long", "the amount is wrong"
- Only text in, text out: `claude-apps`, `openai-apps`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Designing, trying with your own voice and invented papers | Recording **others**. In many countries a crime without consent |
| | Real calls, faces, papers of customers |
| | Calling people by a machine |

Say that a machine is speaking. In the EU, this is a duty by the AI Act. Recognizing people by voice or face is strictly limited: not without a lawyer. Never copy the voice of a real person without a written yes.

## Steps

### 1. What should be right at the end?

"Order number, date, problem" - and not "a good talk". "Amount, tax, IBAN" - and not "read the invoice". Each field gets a goal, and a price for a mistake.

### 2. Is the picture or the voice needed?

A PDF with real text: take the text out, without AI. A form on the web is better than a telephone robot. Only then go on.

### 3. Voice: chain or live model?

| | Chain: listening -> text model -> speaking | Live model: voice in, voice out |
|---|---|---|
| Good | Each step can be seen, changed, checked. Cheaper | Quick, natural, hears the tone |
| Bad | Slower, tone is lost | Dearer, difficult to check |
| For | Telephone with rules, other languages, strict fields | Talking freely, learning, games |

### 4. The budget of time

From the end of the sentence until the first sound: below 800 ms feels good, above 1.5 s people speak again. Write it down for each step. See [voice](references/voice.md).

### 5. Talking is taking turns

When has the person finished? What if they interrupt? What if there is noise? This makes up half of the quality. Stop speaking **at once** when they begin. And remember only what was really heard.

### 6. Documents and pictures

```
look at it: turned, sharp, which kind? -> read into fixed fields -> check by code -> doubtful: a person
```

Ask for each field: value, **where** it stands, and "not there" as a good answer. Details in [vision](references/vision.md).

### 7. Check by code

Net + tax = gross. IBAN has check digits. Date is possible. Order exists. Repeat spelled numbers: "You said 4, 7, 1, 1. Right?"

### 8. A way to a person

Three times not understood, angry, sensitive, or "I want a person": at once. With a summary, so that they need not begin again.

### 9. Test with real life

Dialects, children, car, bad line, two people at once. Phone photos: shadow, crumpled, at an angle, coffee. At least 100, measured by **field**, and by group.

### 10. Watch it

Share finished alone, by field how often people correct, time until the first sound p95, how many hang up, cost for each finished case.

## Done when

- Goal for each field was reached with 100 real cases, and by group
- p95 until the first sound is measured on the **real** way (telephone, mobile network)
- Invented values: counted, and caught by checks
- Consent, notice and time of deletion are written, and somebody responsible has signed

## Common mistakes

- Demo in a quiet room with a good microphone.
- Reading out lists and links.
- "95% of the letters are right." And each tenth amount is wrong.
- Asking how **sure** the model is, and believing the number.
- A picture with 4,000 pixels for a question that needs 800, or the other way: small text made smaller.
- Keeping recordings, because "we might need them".

## Files

| Open | When |
|---|---|
| [references/voice.md](references/voice.md) | Time, turns, telephone, text for speaking, faults |
| [references/vision.md](references/vision.md) | Papers, tables, counting, size, faults |
| [references/failures.md](references/failures.md) | You have a sign, and look for the cause |
| [references/example.md](references/example.md) | A telephone robot for a dentist |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

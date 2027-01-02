---
name: breach-drill
description: "Prepares and leads a practice session in which a team plays through a break-in at a table, without touching any system, and turns what was missing into a few finished tasks. Use for a tabletop exercise, incident response training, ransomware practice, 'are we prepared for an attack?', contact lists and decisions for the bad day, or evidence of practice for auditors, insurance or customers."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Breach drill

On the day of an attack no one reads a plan for the first time. What helps is that the five people involved have already sat together once, and know who decides, who calls whom, and where the printed page is. This skill leads such a practice in two hours. It happens with words. No system is touched, no one is tricked.

## When to use

- No one knows who decides in an attack
- There is a plan, and no one has used it
- New management, new systems, a new supplier
- Auditors, insurance or customers ask for practice
- After an incident elsewhere: "What would we have done?"
- Not during a real attack. That is `security-incident`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Writing the story, leading the session | Inviting people from outside, such as customers or press |
| Asking "how would you do that?" | Really doing something: switching off, restoring, calling a supplier |
| Writing down gaps | Showing the result to someone outside |

Say it at the beginning and write it on every page: **THIS IS A DRILL.** If someone receives a page without context, they must understand it at once.

## Steps

### 1. One question

Choose what you want to learn: "Can we decide within an hour whether to cut the shop off?" One question, not seven. It decides the story and who sits at the table.

### 2. The right people

Five to eight: someone who decides, technology, customer service, data protection or law, and a writer. The person who usually solves everything gets a special role: they are on a plane. That shows the truth.

### 3. The story

Use [the form](assets/DRILL.md) and one of the [stories](references/stories.md). It should fit your systems and be unpleasant, but not hopeless. Four to six new pieces of information, every 15 minutes. At least one is uncertain, and one turns out to be wrong.

### 4. Two hours

| Minutes | What |
|---|---|
| 10 | Rules: no one is tested, "I would look it up" means: show me where |
| 80 | The story, piece by piece. Each time: what do we know, what do we do, who decides, whom do we tell? |
| 20 | Everyone says one thing that worked and one that was missing |
| 10 | Choose at most five tasks, with name and date |

### 5. Lead by asking

Do not help. Ask: "Who exactly calls? Where is the number, if the mail is down? Who may decide that at night? How do you know this?" Write down the time of each decision.

### 6. Really try three small things

Without danger, in the room: call the number of the insurance (announced before), open the printed contact list, log in with the emergency account. Usually one of the three fails. It is the most valuable minute of the day.

### 7. Turn gaps into tasks

At most five. Each with a name and a date within 30 days. The first one is done today: print the list.

### 8. Repeat

Every half year, with another story, and with the tasks of the last time as the first question.

## Done when

- The question from step 1 has an answer
- The times of the decisions are written down
- Three small things were really tried
- At most five tasks have names and dates, and the next drill has a date

## Common mistakes

- A story with seven problems at once. People laugh and learn nothing.
- Only technology at the table. The hard questions are about customers, money and law.
- Looking for a guilty person.
- A report with 40 points and no one who does them.
- Testing people with false emails without telling the management. That is something else, and needs its own permission.

## Files

| Open | When |
|---|---|
| [references/stories.md](references/stories.md) | Five stories with their pieces of information |
| [references/failures.md](references/failures.md) | The session goes wrong, or nothing follows |
| [references/example.md](references/example.md) | Two hours in a company with 60 people |
| [assets/DRILL.md](assets/DRILL.md) | The form for leader and writer |

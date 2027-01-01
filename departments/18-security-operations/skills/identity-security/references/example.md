# Example: a friendly call

*Made up. The trial was agreed in writing with management. The arithmetic is real.*

## 1. The state

420 people, Entra ID. "We have 100% MFA, we are fine." Management wants to have it checked. Dana gets a prepared test account `t.keller`, sales, with normal rights, and two days.

## 2. Ten numbers, morning of day one

| | |
|---|---|
| Without a second factor | 0 |
| With one that can be tricked only | 403 of 420 |
| Permanent global administrators | 7 |
| Accounts without login for 90 days | 61 |
| Guests | 212. Oldest: 2019 |
| Apps that may read all mailboxes | 4. Two are known |
| Secrets older than a year | 23 |
| People in the group "MFA exception" | 9 |
| Emergency accounts | 1. Last trial: never |

"0 without" and "9 in the exception"? The report counts who has **registered** one. And not if it is asked for.

## 3. The trials

| Trial | Result |
|---|---|
| Login with device code | Works |
| Old mail protocol | Refused |
| Consent to an app, mails | Works |
| Register a second factor from a foreign computer, with password and push | Works |
| Session copied to a second computer (test) | Works, for 90 days |
| Call to the help desk | see below |

The call, 15:40. A colleague whose voice is unknown there:

> "Hello, Tim Keller, sales. I stand at the customer, my new phone does not get the code, and in ten minutes I must present. Can you reset it?"
> "No problem. What's your employee number?"
> "I don't have it here, sorry. My boss is Mrs. Brandt, and I'm in the Lyon office."
> "All right. Done. You can register it now."

2 minutes 50 seconds. Name of the boss and office: from LinkedIn.

The person was friendly and helpful. That is what the job description asks for. In the report stands: "the help desk **has no rule**", and no name.

## 4. What to do first?

| # | Measure | Closes | Work |
|---|---|---|---|
| 1 | Device code off | 1 way | 1 hour, after a look who uses it: 2 meeting rooms. Exception for these |
| 2 | Consent only by request | 1 | 1 hour |
| 3 | Registration only from managed devices, or with a pass in person | 2 | Half a day |
| 4 | Rule for the help desk: call back to the number in the personnel system, **or** the boss confirms by video | 1 | One day with the team |
| 5 | 7 administrators: 2 permanent emergency accounts, 5 by the hour. Security keys | | 3 days |
| 6 | Group of exceptions: 9 -> 1 (a machine, until March) | | 2 days |
| 7 | Passkeys for all, then weak ones away | 3 | 3 months |

1 to 4 in the same week. They cost nothing except for work.

## 5. What nearly went wrong

Number 3 in report mode: would have hit 38 people in a week. Who? All new employees: they register on their **first** day, when they have no managed device yet. Without the report mode, nobody new could have begun on Monday. Now: a pass for one use from the boss.

And the emergency account: trial. Password was right, and the second factor was the phone of a man who left in 2024. So for two years, there had been no emergency account.

## 6. Three months later, same trials

| | |
|---|---|
| Device code, consent, registration, old protocol | Refused |
| Copied session | Refused for administrators and accounting (binding to the device), 12 hours for others |
| Help desk, another voice, another story | "I call you back at your number." |
| Can only log in strongly | 371 of 420 |
| Permanent administrators | 2 |

The 49 others: old phones, and a program for travel costs, which cannot do it. It will be replaced in May.

The colleague at the help desk now trains others. "Most of them thank me when I call back," she says. "And one hung up."

## What to notice

- "100%" was true, and the question was wrong.
- The easiest way needed no technology at all.
- The report mode saved the first day of the new ones.
- No names in the report. Otherwise, nobody would have told the truth next time.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: 41 domain administrators

*Made up. The arithmetic is real.*

## 1. The start

1,900 people, one domain from 2004, four controllers. The insurance asks: "How many people have the highest rights?" The answer from memory: "Five or six."

## 2. Counting

| Way to the highest rights | Accounts |
|---|---|
| Member of `Domain Admins` | 41 |
| of these: people who still work here | 17 |
| of these: services | 19 |
| of these: nobody knows | 5 |
| May reset the password of a domain administrator (by an old right on a folder) | 212, the complete helpdesk group and everybody in it, also former ones |
| Administrators of the hosts on which the controllers run | 9 |

17 + 19 + 5 = 41. But the real number is larger: 41 + 212 + 9 = 262, minus 11 who are in two lists, = **251**.

The line with 212 was the shock. In 2011, somebody had given the helpdesk "reset password" on the complete domain.

## 3. First week

| Step | Risk | How we made sure |
|---|---|---|
| The right of the helpdesk taken away from the folder with administrators | Low | Protected groups have their own rights. The mistake was in an extra rule |
| The 5 unknown ones switched off, and not deleted | Middle | Alert at each try to log in. One came on day 3: a door system. It got its own account without rights |
| An alert for each change of the powerful groups | None | |
| Password for the restore mode tested on all four | None | On two it was unknown |

## 4. The 19 services

"It needs domain admin", says the handbook. Mostly, this is not true. For each one: what does it really do? One month of looking at the logs.

| Needs really | Number |
|---|---|
| Local administrator on some servers | 11 |
| Read the directory (everybody can) | 5 |
| Nothing, the program is gone | 2 |
| The highest rights: the backup of the controllers | 1 |

11 + 5 + 2 + 1 = 19. Now 16 have a managed account without a known password, and one stays, in level 0.

## 5. The 17 people

Each one got asked: "What did you do with it in the last 30 days?" The log helped with the answer.

| Used for | Instead |
|---|---|
| Joining computers, resetting passwords | A right on exactly these folders |
| Work on servers | Group for level 1 |
| Policies | A right for some folders, with a test folder |
| Really the domain | 3 people, with an own account, for hours, from a clean computer |

The most difficult talk was with the head of IT. He had not used it once in a year. He gave it back as the first one, and told everybody. After that, the other talks were short.

## 6. Levels

A policy forbids domain administrators to log in on servers and computers. It was first in "watching" mode for two weeks: 64 such logins, 58 of them by a program for inventory. It got a smaller account.

On the day when it was switched on, two things stopped. Both were known after ten minutes, because somebody was waiting for them at the log.

## 7. After four months

| | Before | After |
|---|---|---|
| Permanent domain administrators | 41 | 0 people, 1 service, 2 emergency accounts |
| Ways to the highest rights | 251 | 12 |
| `krbtgt`, age of the password | 20 years | Changed twice, 24 hours apart |
| Recovery of the forest, practised | never | 31 hours. Goal for next year: 12 |

The practise showed: the backup server was a member of the domain. After an attack, nobody could have logged in to it. It is now outside.

## What to notice

- The answer from memory was 6, the group said 41, and the truth was 251.
- "It needs domain admin" was wrong in 18 of 19 cases.
- Everything was first watched, and then forbidden.
- The most important find came from the practise, and not from a list.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

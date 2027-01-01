# Example: a repository before being opened

*Made up. Without values, as in life.*

## 1. Occasion

A tool of the company shall become open source. 7 years, 4,100 commits. "We have looked, there are no passwords in it."

## 2. Search

| | Finds | Real |
|---|---|---|
| Present files | 3 | 0. Examples |
| History | 88 | 6 |
| Images (9 versions, public for 2 years!) | 4 | 2 |
| Package, already published | 1 | 1 |
| Logs of the pipeline | 12 | 1 |

88 finds read, two hours. 61 times the same test key, 21 check sums.

The images had been public for a long time. Nobody had counted them as "publishing".

## 3. The real ones

| | Kind | Visible since | Valid | Could |
|---|---|---|---|---|
| S1 | Cloud key | 2021, history and **image** | Yes | Write into all storage |
| S2 | Database, test | 2019 | Yes | Test. And the password was the same as in **production** |
| S3 | Chat webhook | 2022 | Yes | Write messages |
| S4 | Key for signing sessions | 2020, image | No, changed 2023 | Until 2023: log in as anybody |
| S5 | Token for publishing | Log of the pipeline, 2025 | Yes | Publish the package |
| S6 | Key of a **customer** | 2023 | Unknown. Not tried | |

(Some appear at several places: 6 different ones, 10 places.)

## 4. Order of the day

10:20 S1 deactivated. At 10:31, a program for backups reports an error: nobody had known that it used it. New key with right for **one** place. 10:50 good.

11:00 S6: customer called.

11:30 S5 deleted. Publishing now without a token.

12:00 S2: both passwords new. Two connected programs forgotten, 15 minutes of disturbance.

13:00 S3 new.

14:00 **Each old one tried**: refused. Written down.

## 5. Was it used?

S1: log for 400 days. Calls from own addresses, and on 9 days from two unknown ones: lists the storage, loads nothing. From February. So strangers have had it for 11 months.

Is it an incident? Yes, a small one. Reported to those responsible. What could they have loaded: log for reading was not switched on for two storage places. Says so in the report. Switched on.

## 6. Clean up

History? New repository with one commit, the old one stays closed. Three old developers were sad about the history. Their names stand in the file with thanks.

Images and package: all old versions withdrawn. Built anew without `COPY . .`.

## 7. Prevent

- Check before the commit, at the push, in the pipeline
- Trial with an invented key in the right form: stopped at all three. At the second trial, split over two lines: **not** stopped. That is the limit. Written down
- Storage and package: identity instead of a key. 4 of 6 kinds no longer exist

## What to notice

- "We have looked" meant: today's files.
- The image was public for two years, and the most important key was in it.
- The one that nobody knew (backup) was the reason why nobody had exchanged it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

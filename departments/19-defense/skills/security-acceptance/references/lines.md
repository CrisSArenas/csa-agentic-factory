# Thirty sentences to choose from

Each can be wrong, and each can be tried. Take those that fit, and change the words to your product. The numbers in brackets are chapters of OWASP ASVS 5.0, if someone asks.

## Foreign data (V8)

1. A user who asks for a record of another customer gets 404, for each kind of record.
2. Lists, search and exports show only own records, also with a changed filter.
3. A file cannot be opened without a login, and not with the login of someone else.
4. A user cannot change their own role or company by sending extra fields.
5. A removed member has no access after one minute, also with an open session.

## Login and sessions (V6, V7)

6. 20 wrong passwords in a row make the next tries slow, and do not lock the account.
7. After a change of the password, all other sessions have ended.
8. A recovery link works once, and not after its time.
9. The answers for known and unknown addresses are equal, in text and in time.
10. Administration asks for a second factor that cannot be typed into a false page.

## Input and files (V1, V2, V5)

11. Text with special signs appears on the page as text.
12. An extra or wrong field gets 400, and nothing is stored.
13. A file with a wrong content or above the limit is refused.
14. The server makes no request to an address inside your own network, whatever a user sends.

## Money and things that cannot be undone (V2)

15. The same payment sent twice is charged once.
16. Prices and sums come from the server. A changed value from the browser has no effect.
17. A changed bank account needs a second confirmation, and the old contact gets a message.
18. Deleting a customer can be taken back for 30 days.

## Operation (V13, V16)

19. The program does not start in production with debug on, or with a missing secret.
20. Error pages contain no path, query or version.
21. Logs contain no passwords, tokens or card numbers. Checked with an invented word.
22. A strange number of refused requests rings at a person within 10 minutes.
23. The backup was restored in the last 90 days, by someone other than the person who built it.
24. Nobody can push to the main branch without a review and green checks.

## Interfaces and agents (V4)

25. Each route has an upper limit for size and number.
26. A webhook with a wrong signature, or an old one sent again, is refused.
27. A partner key can be changed without a break.
28. An agent cannot send to an address that is not in the customer file, whatever it reads.
29. An action of an agent that cannot be undone needs a yes that shows facts from the database.
30. The switch stops all agents within 10 seconds.

## How to write your own

Who + does what + gets which answer. Then ask: how would I show in one minute that this sentence is **false**? If you cannot think of a way, the sentence is too vague.

Checked on 2027-01-01: the chapters in [OWASP ASVS 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en).

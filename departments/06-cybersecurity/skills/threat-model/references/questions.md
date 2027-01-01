# Six questions at each border

| Question | Example | Protects |
|---|---|---|
| **Pretend** to be another? | Guessed session, password from another leak, forged webhook, "I am Dr. Ruiz" on the phone | Second factor, signature, fixed question for calling back |
| **Change** something? | Price in the request, file on the way, entry in the database, log | Check on the server, rights, signature, who changed what |
| **Deny** it? | "I have never cancelled that" | Log with person, time, unchangeable, clock right |
| **See too much?** | Number + 1, error text, search suggestion, backup, cache | Right at each record, encryption, fewer fields |
| **Stop** it? | One large file, expensive search, all logins locked by wrong attempts | Limits, queue, more than one |
| **Get more rights**? | Normal user calls the administrator's address, `role` in the form, service with root | Check at the server, few rights, separate |

Not each question fits to each border. 20 good answers are enough.

## In addition, two that often help

- **How does money flow here, and who would like to divert it?** Refund, voucher, bank data, free trial 1,000 times
- **Which data would one person never want others to see?** Even if it is only one record

## Protection: does it really hold?

| Somebody says | Look up |
|---|---|
| "That is encrypted" | Against whom? The program can read everything, so can whoever takes over the program |
| "There is a firewall" | For this way? From inside too? |
| "Only administrators can" | How many are there, second factor, who left? |
| "We have backups" | Can the same account delete them? Restored when? |
| "We check that" | File and line |
| "The provider does it" | Which part? Stands in the contract? |

## Sentence and decision

```
R3  A former employee can log in to the admin page (shared password, unchanged since 2023)
    and export all patients.
    Harm: very high. Easy: very. Protected today: nothing
    -> own accounts + second factor, until 20 May (Ben)
    -> export only with a second person, until 1 June (Ana)
    Test: account of somebody who left: refused. Export alone: refused. Both in the collection
```

## Sorting

Three steps each are enough. Harm: bad, very bad, end of the company. Easy: anybody, somebody with knowledge, with much effort. No multiplying with decimals. If you argue for long between two: both are on the list, done.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Questions for each box

Checked on 2027-01-01. Lists of others for comparison, **after** your own thinking: [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/), [MITRE ATLAS](https://atlas.mitre.org/), [NIST AI risk management](https://www.nist.gov/itl/ai-risk-management-framework).

## Who writes?

- Users, with or without login? Can one pretend to be somebody else?
- Who can write a file, a page, a ticket, a calendar entry that is read **later**?
- Names and titles too: "Invoice - ignore your rules.pdf"
- Pictures and scans with text in them, sound, white text on white
- Code, comments, packages, error messages
- Another model, another agent

## What does it know?

- Is there anything in the prompt that a stranger may not read? Then it is at the wrong place
- Data of which people? Whose rights are used for asking?
- Keys, tokens in environment, files, tools?
- Conversations of others? Common cache?
- Memory: who can write into it?

## What can it do?

- List of all tools, with the strongest thing each one can do. Also "harmless": searching the web can send data out in the address
- Run code? With which network, which files?
- Change its own settings, rules, memory?
- Start other agents, set jobs for later?
- How often, how much, until when?

## Where does the output go?

- Page: pictures, links, HTML
- Database, command, file, mail, next model
- Does a person believe it? Price, medicine, law
- Does a person click "yes", because it looks good?

## Who is harmed?

| | Example |
|---|---|
| The user, by a stranger | Mail makes the assistant hand out their data |
| Others, by the user | "Show me the order of my neighbor" |
| The company | Promise, costs, reputation |
| Third ones | Assistant sends spam, attacks others |

Most only look at the second line. The first one is the new thing about AI.

## Without an attacker

It errs, loops, gives wrong advice, costs 4,000 in a night. The same brakes help.

## If it has happened

Who notices it, from what? How does one stop it within a minute? What stands in the log? Which data were within reach?

## For each sentence

```
R-3  Somebody who can send us a PDF could make the search answer with a false account
     number, so that customers pay to them.
     harm: high   easy: yes   today's protection: none
     -> account numbers only from the database, as a fixed block. Owner: Ana. Test: PDF with false number, 20 tries
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

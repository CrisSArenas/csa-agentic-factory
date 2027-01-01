# The quality standard

What an agent or skill needs before it may enter this repository. `python tools/factory.py check` tests the parts that a program can test. The rest is for the author.

## The idea

A strong model already knows the basics. So do not explain what a pod or an index is. Write what a **senior person** knows, and a good model gets wrong under pressure:

- the order in which to look at things
- the choice between two options that both sound right, and the price of each
- signs that mean something else than they seem
- what counts as proof in this field
- where a mistake cannot be undone

If a sentence would be just as true for any other topic, delete it.

## A skill is a kit

```
skills/NAME/
|-- SKILL.md             the method: 600 to 1,300 words
|-- references/          at least 3 files, each 350 words or more
|   |-- failures.md      sign, cause, proof, repair
|   |-- example.md       one case from start to end
|   `-- decisions.md     which option, when, and what it costs
|-- scripts/             only where they help, with tests
`-- evals/cases.json     typical requests, good and bad answers
```

`SKILL.md` and its references have at least 2,500 words together.

| Part of SKILL.md | What belongs there |
|---|---|
| Description | What it does, then "Use when", with words that people really type, such as error messages. This text decides if the skill is opened |
| When to use | Also when **not** to, with the name of the better skill |
| Safety | What is free to do, and what needs a yes from the owner. For everything that touches real systems |
| Steps | In the order of a good expert. Each step ends with something you can see |
| Done when | Facts, not feelings |
| Common mistakes | What really happens, and not "be careful" |
| Files | Which file to open at which moment |

**Failures** are the heart of the kit. For each one: the sign (with the exact message), the cause, how to **prove** it, and the repair. Say when the sign is a trap.

**The example** is made up, and says so. Its numbers must add up. It shows one wrong idea that was given up because of evidence.

**Scripts** read by default. A script that changes something says so in its name and first line. They work on Windows, Mac and Linux, need no packages when possible, never print secrets, and say clearly when they could not run. Exit codes: 0 fine, 1 problem found, 2 could not run, 3 incomplete.

**Cases**: at least 3 requests that should open the skill, and 2 similar ones that should not. At least one is a trap, where the easy answer is wrong.

## An agent is an expert

700 to 1,700 words, with these parts: Job, When to use, How it thinks, Decision rules, Steps, Warning signs, Proof, Hands back, Stop and ask, Never, Example.

- **Job** says what it owns, and which agent gets the rest.
- **How it thinks** lists the questions a senior person asks first.
- **Decision rules** are a table: situation, choice, reason.
- **Hands back** is a fixed format that another agent can read.
- **Tools:** only what the job needs. Reviewers cannot edit.

## Facts

- Platform facts come from official pages, read for this purpose. Not from memory.
- Each platform kit ends one reference with the links and the date: `Checked on 2026-12-31`.
- Prices, limits and versions change. Give the rule and the link, and tell the reader to look again.
- What could not be confirmed is left out, or marked as not confirmed.
- A rule of thumb is called a rule of thumb.
- Say "Not connected to or approved by ..." for products of others.

## Language

Short sentences. Common words, and the exact technical term where there is one. Result first, then the reason. Tables for choices, lists for steps. No filler, no advertising.

## Original

Written new. No sentences, tables or code from other projects. Only the exact names and commands of a product are the same.

## Examples of the level

[Kubernetes troubleshooting](../departments/13-servers/skills/kubernetes-troubleshooting/SKILL.md), [network troubleshooting](../departments/14-networking/skills/network-troubleshooting/SKILL.md), [security audit](../departments/06-cybersecurity/skills/security-audit/SKILL.md), [Snowflake cost](../departments/10-data-platforms/skills/snowflake-cost/SKILL.md), [Databricks specialist](../departments/10-data-platforms/agents/databricks-specialist.md).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

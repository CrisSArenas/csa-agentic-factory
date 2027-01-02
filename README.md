![CSA Agentic Factory](docs/assets/banner.svg)

# CSA Agentic Factory

**A software factory made of AI agents.** You bring the goal. A manager splits the work, gives it to the right specialists, tracks them, and lets nothing out before it is checked and reviewed for security.

Created by **[Cristian Arenas](https://github.com/CrisSArenas)**

[![License](https://img.shields.io/badge/license-Apache_2.0-0b7285)](LICENSE) [![Agents](https://img.shields.io/badge/agents-128-1f2937)](TEAM.md) [![Skills](https://img.shields.io/badge/skills-187-1f2937)](SKILLS.md) [![Departments](https://img.shields.io/badge/departments-20-1f2937)](#the-departments)

---

## Start in one minute

In Claude Code:

```
/plugin marketplace add CrisSArenas/csa-agentic-factory
/plugin install csa-factory-floor@csa-agentic-factory
```

Or put it into your project, with the board, the loops and the checks:

```
git clone https://github.com/CrisSArenas/csa-agentic-factory
cd csa-agentic-factory
python tools/factory.py install --to PATH/TO/YOUR/PROJECT
```

It installs the base and only the specialists that fit your project. For Codex, add `--agent codex`. Then tell your agent:

> Use the start skill. I want to ...

New here? [Your first day](docs/first-day.md) has six small jobs. More in [Getting started](docs/getting-started.md), and when something does not work, in [Solving problems](docs/problem-solving.md).

---

## How it works

```mermaid
flowchart LR
    You([Your goal]) --> M[factory-manager]
    M --> P[planner]
    P --> B[(The board)]
    B --> A1[specialist]
    B --> A2[specialist]
    B --> A3[specialist]
    A1 --> C{Checks, review,<br/>security}
    A2 --> C
    A3 --> C
    C -- not yet --> B
    C -- passed --> I[integrator]
    I --> Yes([You approve])
```

1. **You say what you want.** It asks only what it cannot find out.
2. **The work is divided** into small tasks with one owner and one check each.
3. **Specialists build,** each in a separate copy of the code.
4. **The tool runs the checks.** An agent that says "done" is not enough.
5. **Someone else reviews,** with a security review for risky parts.
6. **You approve.** Nothing is merged or released without you.

**Or give it one goal,** and let it plan, build, check and plan again until the goal is reached:

```
factory run goal "Customers can download their invoices"
```

You can see everything at any time:

```
TASK  AGENT             STATUS           ROUND  TIME  TITLE
T-01  backend-builder   done             1/5    -     Save the photo
T-02  frontend-builder  building         2/5    4m    Show the photo
T-03  test-engineer     waiting on T-02  0/5    -     Test the full flow
```

---

## The departments

Install all of them, or only what you need. They all look the same inside.

| | Department | What it does |
|---|---|---|
| 00 | [Factory floor](departments/00-factory-floor/README.md) | Understands, plans, divides and tracks |
| 01 | [Software](departments/01-software/README.md) | Apps, APIs and screens |
| 02 | [Data engineering](departments/02-data-engineering/README.md) | Pipelines, tables and trusted numbers |
| 03 | [AI engineering](departments/03-ai-engineering/README.md) | Prompts, search in documents, tests, training |
| 04 | [AI systems](departments/04-ai-systems/README.md) | Agents, tools, memory and teams of agents |
| 05 | [AI security](departments/05-ai-security/README.md) | Protects AI apps and agents |
| 06 | [Cybersecurity](departments/06-cybersecurity/README.md) | Finds security bugs and proves the fix |
| 07 | [Pentest](departments/07-pentest/README.md) | Tests your own running apps, with permission |
| 08 | [Quality](departments/08-quality/README.md) | Honest second opinions |
| 09 | [Release](departments/09-release/README.md) | Gets it to users and watches it |
| 10 | [Data platforms](departments/10-data-platforms/README.md) | Databricks, Snowflake, BigQuery, Fabric, Redshift, dbt, Airflow, Spark, Kafka |
| 11 | [Databases](departments/11-databases/README.md) | Postgres, MySQL, SQL Server, MongoDB, Redis, search and vectors, recovery |
| 12 | [Cloud](departments/12-cloud/README.md) | AWS, Azure, Google Cloud, Vercel, Cloudflare, rights, cost, moving |
| 13 | [Servers](departments/13-servers/README.md) | Linux, Windows, Active Directory, Kubernetes, containers, Terraform, Ansible, backups |
| 14 | [Networking](departments/14-networking/README.md) | Design, routing, switches, firewalls, DNS, certificates, VPN, load balancing, automation |
| 15 | [Reliability](departments/15-reliability/README.md) | Goals, monitoring, tracing, on-call, capacity, failure tests, disaster recovery |
| 16 | [AI platforms](departments/16-ai-platforms/README.md) | Claude, OpenAI, cloud AI, open models, serving, GPUs, agent frameworks, MLOps, voice and vision |
| 17 | [App platforms](departments/17-app-platforms/README.md) | TypeScript, React, Python, Java, .NET, Go, Rust, iOS, Android, cross-platform |
| 18 | [Security operations](departments/18-security-operations/README.md) | Incidents, evidence, detection, hunting, logging, SIEM, identity, cloud and network reviews, vulnerabilities, compliance |
| 19 | [Defense](departments/19-defense/README.md) | Builds protection into apps, logins, interfaces and AI agents, proves it, and practices for attacks |

Not sure which one? [Find a specialist](docs/find-a-specialist.md). All agents: [TEAM.md](TEAM.md). All skills: [SKILLS.md](SKILLS.md).

### What is inside

| | What you get |
|---|---|
| **A skill** | A method with steps and a clear end, reference pages for decisions and failures, one complete example, and where it helps a small script or a form to fill in. It says what needs your yes |
| **An agent** | A role with what it needs first, how it thinks, a table of decisions with reasons, typical cases, the skills it opens, warning signs, what counts as proof, a filled-in sample of its result, and things it never does |
| **A department** | A lead, specialists, shared words and rules that are never skipped |

Good places to look first: [review-code](departments/08-quality/skills/review-code/SKILL.md), [snowflake-cost](departments/10-data-platforms/skills/snowflake-cost/SKILL.md), [kubernetes-troubleshooting](departments/13-servers/skills/kubernetes-troubleshooting/SKILL.md), [agent-defense](departments/19-defense/skills/agent-defense/SKILL.md), [factory-manager](departments/00-factory-floor/agents/factory-manager.md).

---

## Ways to run many agents

| Orchestrator | When | | Loop | Repeats until |
|---|---|---|---|---|
| [Pipeline](orchestrators/pipeline.md) | Step after step | | [Story](loops/story.md) | Every task is finished |
| [Panel](orchestrators/panel.md) | Independent opinions | | [Metric](loops/metric.md) | A number reaches its target |
| [Arena](orchestrators/arena.md) | The best solution wins | | [Fix](loops/fix.md) | The checks are green |
| [Swarm](orchestrators/swarm.md) | Many similar tasks | | [Review](loops/review.md) | The review passes |
| [Crew](orchestrators/crew.md) | A lead and specialists | | [Upkeep](loops/upkeep.md) | The cleanup list is empty |
| [Factory line](orchestrators/factory-line.md) | Tickets keep arriving | | | |

Every loop has a limit on rounds and time, and stops when it is stuck. Read [ORCHESTRATION.md](ORCHESTRATION.md).

---

## Security in every step

- **Protection first.** The [Defense](departments/19-defense/README.md) department builds it, and proves that it holds.
- **Every change:** checks, a secret scan and a review.
- **Logins, payments, personal data, uploads, agents:** also a separate security review.
- **Findings** are `confirmed`, `needs proof` or `rejected`. What nobody looked at is called `not reviewed`, never safe.
- **Pentests** need your permission in a [scope file](templates/SCOPE.md). No file, no test.

Before you install a skill from anywhere, look inside it:

```
python tools/factory.py scan PATH/TO/SKILL
```

These are guard rails, not a wall. [Safe use](docs/safe-use.md) says what is protected and what is not.

---

## Recipes

[New app](playbooks/new-app.md) | [New feature](playbooks/new-feature.md) | [Fix a bug](playbooks/fix-bug.md) | [Improve old code](playbooks/improve-old-code.md) | [Data pipeline](playbooks/data-pipeline.md) | [Answers from documents](playbooks/rag-app.md) | [Agent system](playbooks/agent-system.md) | [Protect your app](playbooks/protect-your-app.md) | [Security audit](playbooks/security-audit.md) | [Pentest your app](playbooks/pentest-own-app.md) | [Release](playbooks/release.md) | [Ready for production](playbooks/production-ready.md) | [Something is down](playbooks/outage.md) | [Start in the cloud](playbooks/cloud-start.md) | [Move a data platform](playbooks/move-data-platform.md) | [Build a network](playbooks/new-network.md) | [Cut the bill](playbooks/cut-costs.md) | [Ready for an audit](playbooks/ready-for-audit.md)

Also: [templates](templates/README.md), [examples](examples/README.md) and [docs](docs/README.md).

---

## What it believes

1. **Small first.** One agent before many. One page before ten.
2. **Proof before "done".** A command decides, not a feeling.
3. **The builder does not approve.** Someone else looks.
4. **Guard what cannot be undone.** Data, money, secrets and messages need a person.
5. **Say what is missing.** Honest gaps are better than a green lie.

No database, no server, no telemetry. One Python file and plain Markdown.

---

## License

Copyright 2026 **Cristian Arenas**. Licensed under the [Apache License 2.0](LICENSE).

Use it, change it and share it, also at work. The license explains what to keep when you share a copy: the copyright notices, the license and the [NOTICE](NOTICE) file. To cite it, use the "Cite this repository" button on GitHub or [CITATION.cff](CITATION.cff).

Built something with it? If you like, show it in your README:

[![Built with CSA Agentic Factory](https://img.shields.io/badge/built_with-CSA_Agentic_Factory-0b7285)](https://github.com/CrisSArenas/csa-agentic-factory)

```
[![Built with CSA Agentic Factory](https://img.shields.io/badge/built_with-CSA_Agentic_Factory-0b7285)](https://github.com/CrisSArenas/csa-agentic-factory)
```

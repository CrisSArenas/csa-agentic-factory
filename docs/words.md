# Words

Short explanations of words that appear again and again.

## This framework

| Word | Means |
|---|---|
| **Agent** | An expert with a role and limits, described in one file. It works on its own and brings back a result |
| **Skill** | A method with steps, reference pages, an example, and sometimes a script or a form. It is read when it is needed |
| **Department** | Agents and skills for one field, with their own rules |
| **Lead** | The agent of a department that divides work and puts it in order. It does not start others |
| **Playbook** | A recipe for a whole job, across departments |
| **Orchestrator** | A way for several agents to work together, such as a panel or a swarm |
| **Loop** | Work that is repeated until a check passes, with a limit |
| **Board** | The list of tasks with owner, state, files and check, in `.factory/` |
| **Check** | A command that says yes or no. Exit code 0 means yes |
| **Proof** | The output of a command, or a fact that someone else can look at |
| **Gate** | A group of checks that must pass before something goes on |
| **Guard** | A filter in front of commands. It stops or asks before dangerous ones |
| **Owner** | You. The person who decides, and says yes to what cannot be undone |
| **Brief** | The text with which a task is given to an agent |
| **Worktree** | A second copy of your project folder by git, in which an agent works |
| **Stuck** | A task that has used its tries, or had the same problem three times |

## Working with AI

| Word | Means |
|---|---|
| **Token** | A piece of a word. Price and limits are counted in tokens |
| **Context window** | Everything the model sees at one moment. It gets worse long before it is full |
| **Prompt injection** | Text from a stranger that gives orders to the model |
| **Eval** | Real cases with the right answer, used to measure quality |
| **RAG** | Search first, then answer from what was found |
| **MCP** | A standard for connecting tools to AI programs |
| **Hallucination** | An invented answer that sounds right |
| **Sandbox** | A closed place in which a program can do little harm |
| **Cache** | Something remembered, so that it does not have to be paid or calculated again |

## Running and protecting systems

| Word | Means |
|---|---|
| **RTO** | How long something may be down |
| **RPO** | How much work may be lost, in time |
| **SLO** | The agreed goal for a service, such as 99.9% good answers in 28 days |
| **p95** | 95 of 100 are quicker than this. It shows the slow cases that an average hides |
| **Rollout** | Giving something new to a few people first, then to more |
| **Migration** | A change to the form of stored data, or a move to another place |
| **Least privilege** | Only the rights that are needed, and nothing more |
| **Second factor** | A second proof at the login, besides the password |
| **Passkey** | A login key that lives on your device and cannot be typed into a false page |
| **CVE** | The number of a publicly known weakness |
| **CSP** | A rule in a page that says which scripts may run |
| **Exposure** | What can be reached from outside |
| **Incident** | Something that hurts users or data now |
| **Scope** | What may be tested, by whom, until when, in writing |

## Data

| Word | Means |
|---|---|
| **Key** | The columns that make a row unique |
| **Backfill** | Calculating or loading the past again |
| **Pipeline** | A chain of steps that moves and changes data, or that checks and releases code |
| **Warehouse, lakehouse** | Places where data of a company is collected for reports |
| **Partition** | A part of a table, often one day, that can be read or replaced alone |
| **Idempotent** | Doing it twice has the same result as doing it once |
| **Schema** | The form of data: which fields, which kinds |

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

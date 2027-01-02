# Changelog

## 3.0.0 (2027-01-01)

Deeper agents, a department for protection, and a tool that looks after itself.

### Added

- **Department 19, Defense,** with 5 agents and 8 skills: exposure, hardening, rights, login, interfaces, AI agents, proof before a release, and practice for the bad day. Now 20 departments, 128 agents and 187 skills
- 50 forms to fill in, such as a table of rights, a rollout plan, a runbook and a card for an AI agent
- `factory doctor` says what is missing in your setup, and what to do
- A playbook to protect your app, and new pages: your first day, solving problems, and words
- Texts to copy, and a table "when it goes wrong", in every playbook, loop and orchestrator guide

### Changed

- **Agents are rewritten.** Each one says what it needs first, looks before it acts, gives reasons for its decisions, and shows a filled-in result, typical cases and a trap
- Agents can open skills, and know which ones. Every skill is named by at least one agent
- The rules of a department now reach the agents that the tool starts
- `install` takes only what fits your project, unless you name departments
- Updates replace only files that you have not changed. The others are listed
- Python 3.11 or newer
- Simpler language in all skills, and no more empty cells in tables

### Fixed

- Projects in a subfolder of a repository work, and new commits are taken in during longer runs
- Dropped tasks no longer block others, and the tasks of two goals are not mixed
- The guard, the secret scan, the scan for hidden characters and the scope check find more, and stop less that is harmless
- Limits for time and money also stop repairs and the metric loop
- Six scripts that could say "fine" although a part was not read or not run

## 2.0.1 (2027-01-01)

- The long credit line at the end of every file is gone. Skills and agents name the author and the license in their header, other pages end with a short copyright line
- The minimum lengths for skills are lower by the words of that line
- A "built with" badge for those who would like to show it

## 2.0.0 (2027-01-01)

From ten departments to nineteen, and from short notes to complete kits.

### Added

- Nine new departments: data platforms, databases, cloud, servers, networking, reliability, AI platforms, app platforms and security operations. Now 123 agents and 179 skills
- Reference pages for decisions and failures, a complete example and typical requests for the skills. In the pentest department, this covers scope, recon and access so far
- Agents with decision rules, warning signs, proof and a fixed form for handing over
- Scripts with their own tests, for example to compare eval runs, MCP tools, run times and contrast, and to find broken links in docs
- Seven playbooks: production, outage, cloud, moving a data platform, networks, costs and audits
- `factory run goal`, which plans, builds, checks and plans again until the goal is reached
- `install --detect`, which installs only what fits a project
- [Find a specialist](docs/find-a-specialist.md) and [the quality standard](docs/quality-standard.md)

### Changed

- The rules of every department say what is never skipped, and who is next door
- The project's own checks use actions fixed to a commit, and run the tests of all scripts

### Fixed

- `install` left out the `evals` skill
- The check for Python services listed its findings in a different order each time

## 1.0.0 (2026-12-31)

The first version.

- 10 departments with 50 agents and 80 skills
- 6 orchestrators, 5 loops and 10 playbooks
- 12 templates and 3 examples
- One tool with six commands: install, board, run, gate, scan, check

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

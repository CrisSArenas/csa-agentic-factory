# Changelog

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

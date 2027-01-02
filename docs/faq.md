# Questions

**Do I have to use everything?**
No. Install one department, or only copy one skill. Each skill works alone.

**Which agents does it work with?**
The installer supports Claude Code and Codex. The skills are plain Markdown in the open `SKILL.md` format, which other agents can read too.

**Does it work on Windows?**
Yes. The tool is plain Python, version 3.11 or newer. For long runs without a person, use WSL2 or Docker.

**Does it cost anything?**
The factory is free. Running agents uses your own plan or API credit.

**Does it send data anywhere?**
No. The tool has no telemetry and makes no network calls of its own. Your agent talks to its provider as always.

**Will it merge or deploy by itself?**
No. Finished work waits on its own branch for your decision.

**How do I update?**
Install again with the same command. Files that you have changed stay yours. For plugins: `/plugin marketplace update csa-agentic-factory`.

**Should I install everything?**
No. Each description takes a little attention in every session. Without `--departments`, the installer takes only what fits your project.

**What is the difference between Cybersecurity, Pentest, Security operations and Defense?**
[Defense](../departments/19-defense/README.md) builds protection. [Cybersecurity](../departments/06-cybersecurity/README.md) finds mistakes in your code. [Pentest](../departments/07-pentest/README.md) tests your running app, with permission. [Security operations](../departments/18-security-operations/README.md) notices and answers attacks. If you are not sure, begin with Defense.

**Can it attack a website for me?**
No. Only systems that you own or may test, with a complete `SCOPE.md`, and only as far as a proof needs.

**Are the examples real?**
No. They are made up, and say so. The commands, limits and links to products are looked up, with a date.

**What happens when I stop a run?**
The board and the branches stay. Start it again, and it continues.

**An agent says it is done, but the board says it is not. Who is right?**
The board. It ran the check.

**Can I use it in my company?**
Yes. The Apache 2.0 license allows it. Keep the license, the copyright and the NOTICE file.

**Can I change it and publish my version?**
Yes. Keep the copyright notices, the license and the NOTICE file, and say what you changed.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

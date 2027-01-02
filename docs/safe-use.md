# Safe use

## What protects you

| Protection | What it does |
|---|---|
| Separate copies | Loops never work in your own files |
| Checks by the tool | "Done" needs a passed command |
| Secret scan | Known kinds of keys are refused |
| Test protection | Deleted and skipped tests are refused |
| Limits | Rounds, time and repeated failures |
| Scope file | Security tests need permission and a list of addresses |
| `--guard` | In Claude Code: stops or asks before dangerous commands |
| `doctor` | Tells you what is missing in your setup |
| `scan` and `--verify` | Finds hidden dangers and changes in skills |

## What does not protect you

These are guard rails, not a wall. A program that runs on your computer can do what your account can do. The guard looks at the text of a command, and there are ways around that.

**For a real wall,** use a container or virtual machine. The `sandbox-setup` skill explains how. Do this when:

- agents work for a long time without you
- you run code, skills or packages you do not trust
- there are important keys on the computer

On Windows, Claude Code's own sandbox needs WSL2.

## Good habits

1. Read a skill before you install it.
2. Give agents their own keys, with few rights and an end date.
3. Look at the changes before you accept a branch.
4. Keep backups of data that agents can reach.
5. Test only systems you own or may test.
6. Let agents read mails and web pages **or** act with strong rights, not both. The `agent-defense` skill shows how to separate that.
7. Know where the switch is before you let something run alone.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

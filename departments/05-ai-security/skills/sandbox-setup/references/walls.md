# Walls

Checked on 2027-01-01: [Claude Code, Bash sandboxing](https://code.claude.com/docs/en/sandboxing), [Docker security](https://docs.docker.com/engine/security/), [gVisor](https://gvisor.dev/docs/), [Firecracker](https://firecracker-microvm.github.io/), [bubblewrap](https://github.com/containers/bubblewrap).

| Wall | Holds | Does not hold |
|---|---|---|
| Rules of the agent | Mistakes | Ways around |
| Sandbox of the agent for commands | Writing outside, unknown addresses | See below |
| Own user on the machine | Files of others, if rights are right | Kernel, network |
| Container | Files, processes, with settings also rights | Faults in the common kernel. Everything that you give in |
| gVisor | In addition: most faults of the kernel, because calls are caught | Somewhat slower, not everything runs |
| Micro machine (Firecracker, Kata) | Own kernel | More to run |
| Virtual machine | Own kernel, own everything | Shared folders, clipboard, network |
| Other machine, other account in the cloud | Almost everything | What you connect |

## The sandbox of Claude Code for commands

The documentation itself says: it is **no security boundary**. It catches mistakes: a command writes outside of the folder, or wants to an unknown address. What one must know:

- Holds for commands in the shell. Tools for reading and editing files, hooks and local MCP servers run outside of it
- Commands can read most files. Common places with keys are hidden in newer versions, others must be listed
- A command can be asked for outside of the sandbox, and some modes allow that without a question
- Runs on macOS, Linux, WSL2

So: good for daily work with somebody there. For nights, foreign repositories, switched off questions: container or machine, and the agent **as a whole** in it.

## Windows

WSL2 for Linux tools. Windows Sandbox or a virtual machine for foreign programs. In WSL, drives of Windows lie under `/mnt/c`: switch that off in `/etc/wsl.conf`, otherwise your home folder is inside.

## Hosted

Several providers offer closed machines for running code of agents. Ask: what is between customers? Network open at the beginning? How long does something live? Where does it lie? What do logs show?

## What no wall solves

What is allowed inside and goes through an allowed way: agent sends the code to the allowed git server, into a foreign repository. So think about the list and the token, and not only about the wall.

## Choose

Take the strongest that the team really uses. A perfect machine that nobody starts protects less than a container that is always on.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

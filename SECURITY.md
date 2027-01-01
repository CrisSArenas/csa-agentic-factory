# Security

## Report a problem

Found a security problem in this project? Please do not open a public issue. Use the **Security** tab of this repository and choose **Report a vulnerability**. Only the author can read it.

Please write what you found, how to repeat it, and what could happen.

## What counts

- The tool runs something it should not run
- The guard, scope check or secret scan can be avoided in a simple way
- A skill or agent leads to unsafe behavior

## Good to know

- The tool runs the commands in `.factory/config.json` and on the board. Use only files you trust.
- The guard and the scanner find known patterns. They are not a full protection.
- Read [Safe use](docs/safe-use.md) before you let agents work alone.

## Responsible use

The security skills are for systems you own or have written permission to test. You are responsible for how you use them.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Rules for releases

## Who does what

| Need | Agent |
|---|---|
| Go or no go, plan, way back | `release-lead` |
| Checks, builds, deployments | `ci-engineer` |
| Docs and instructions | `docs-writer` |
| Something is broken for users now | `incident-responder` |

## Normal order

`ci-setup` (once) -> `ship` -> `rollout` (if risky) -> `docs-sync`

Before the first real user: `observability`. When it breaks: `incident`.

## One step or several?

| Change | Way |
|---|---|
| Text, small repair, easy to undo | `ship`, at once for all |
| New function | `ship`, switched off, then switch on |
| Money, data, sign-in, new provider, large rebuild | `rollout` with stop values |
| Change to tables | First `schema-change`, then code |
| No way back | Owner hears it in exactly these words, second person, small steps |

## What needs the yes of the owner

Each time, for this commit: merging, publishing, deploying, enlarging a rollout, messages to users, secrets, rights, branch rules, everything that costs money. In an incident, the lead named by the owner decides.

## Rules that are never skipped

1. Nobody releases without the yes of the owner. An old yes does not count.
2. Know the way back before you go forward, and try it.
3. Run the checks on exactly what will be released. Build once.
4. Stop values are fixed before the start, and not changed on the way.
5. At a stop value, go back first and discuss later.
6. A release is finished when somebody has done the main task in the real system.
7. In an incident, limit the harm first and look for the cause later.
8. Save logs and the state before you restart or clean up.
9. Secrets come from a store. In texts, only their names appear.
10. Red is repaired or taken back, and never started again until it is green.
11. Each switch and each exception has an owner and an end.
12. Reviews after failures name causes, and not people.

## Others nearby

| Topic | Where |
|---|---|
| Is the change good? | `08-quality` |
| Security of the pipeline and packages | `06-cybersecurity` |
| Duty plans, goals, load, disaster | `15-reliability` |
| Attack or stolen data | `18-security-operations`, skill `security-incident` |
| Servers, containers, clusters | `13-servers` |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

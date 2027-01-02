# Playbook: protect your app

**Result:** the worst things can no longer happen easily, each protection has been seen working, and everyone knows what to do on a bad day.

This playbook builds protection. It attacks nothing. For your app, your servers and your AI agents.

## Say this to begin

```
Use the protect-your-app playbook for WHAT. It goes live, or is live since, DATE.
What may never happen: THREE SENTENCES.
We have HOW MUCH TIME. Ask me before you switch on anything that could lock people out.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | What may never happen, and who could want it? | `threat-model`, `defense-lead` | Three sentences, confirmed by the owner |
| 2 | What can strangers reach? | `exposure-review` | A table with an owner for each line, needless things closed |
| 3 | Who may see what? | `access-design`, `access-designer` | One place decides. The wrong user gets nothing, tried |
| 4 | Login, sessions, recovery | `login-protection` | Each way in is on the list, also the old app |
| 5 | Queries, input, uploads, secrets, headers | `app-hardening`, `hardening-engineer` | The large decisions hold in one place each |
| 6 | Limits against abuse | `api-protection` | Each route has a maximum, counted by account |
| 7 | Does it use AI? | `agent-defense`, `agent-defender` | The tools refuse the wrong thing, without the model |
| 8 | Packages and pipeline | `dependency-risk`, `pipeline-audit`, `secret-sweep` | Nothing serious is open |
| 9 | Would we notice? | `security-logging`, `observability` | A made alarm reached a person |
| 10 | Prove it | `security-acceptance` | 15 to 30 promises, each test was red once |
| 11 | **Ask:** accept what is open? | owner | Name and end date for each |
| 12 | Practice the bad day | `breach-drill`, `drill-leader` | Two hours, at most five tasks |

## Little time?

| You have | Do |
|---|---|
| One day | Steps 1, 2 and 3. Close what is open without a reason, and try the app with two users |
| One week | Plus 4, 5 and 10 |
| One month | Everything, with steps 3 to 7 side by side. They touch different files, if you divide them well |

## Where you are needed

Step 1, because only you know what would end the business. Each time something strict is switched on: first it only writes to the log, then you say yes. Step 11, because a risk is accepted by a person, never by a tool.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| A plan with 40 protections | It came from a list, not from your three sentences | At most seven. The rest waits |
| "We have a firewall" | The idea of a wall around everything | Ask what one customer sees of another |
| A test is green without the protection | It tests something else | Make it red first, then repair |
| Customers are locked out on Monday | A strict rule without a trial | Back to "log only" for two weeks |
| Foreign data was visible | It may already have been used | Stop here. `security-incident` |
| The protection is gone after a rebuild | It had no test | `security-acceptance`, as a gate before each release |

## What you have at the end

A short list of promises with their proof, a page that says what is accepted and until when, a switch and a telephone list that someone has tried, and a team that has lived through a bad day once, at a table.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)

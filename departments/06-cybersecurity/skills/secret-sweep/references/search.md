# Searching

Checked on 2027-01-01: [Gitleaks](https://github.com/gitleaks/gitleaks), [TruffleHog](https://github.com/trufflesecurity/trufflehog), [GitHub secret scanning](https://docs.github.com/en/code-security/secret-scanning). Options change, `--help` shows yours.

## Tools

```
python tools/factory.py gate                              # files of the project
gitleaks git --redact -v .                                # complete history
gitleaks dir --redact .                                   # files, also those not in git
trufflehog git file://. --no-verification                 # history, does not call the services
trufflehog docker --image my-image:1.4 --no-verification
```

TruffleHog normally **tries** finds at the service. This is a use, see "safety first". It also prints values: output into a file in a protected folder, and delete it afterwards.

## Places

| Place | How |
|---|---|
| History, all branches | `git log --all --oneline -- '*.env' '*.pem' '*.key'`, also deleted files |
| Proposals of forks, tags | Remain at the provider, even if the branch is gone |
| Logs of the pipeline | Search for names of variables, `set -x`, `env`, outputs in errors |
| Images | Each layer: `COPY . .` with `.env`, `ARG TOKEN`. Deleted in a later layer = still there |
| Packages | `npm pack`, look into it. `.npmignore` forgot something |
| Page | JavaScript in the browser, source maps. Everything there is public |
| Apps for phones | Same |
| Notebooks | **Outputs** of cells |
| Tickets, chat, wiki, mails | Search by forms, ask kindly |
| Prompts, traces of agents | `agent-tracing` |
| Terraform state, backups, old laptops | |
| Shared documents | "Accesses.xlsx" |

## Real or not?

| Looks like | Mostly |
|---|---|
| `xxx`, `changeme`, `example`, only zeros | Placeholder |
| In `test/` | Look all the same. Often a real one "for testing" |
| Public key, number of an account, id of an app | No secret |
| Key for a map in the browser | Visible by design. Is it limited to your address? |
| Long random text | Check sum? Otherwise real |
| Expired | Look when, and whether it was used until then |

## Write it down

```
S-04  cloud key, ends with ...7Q2F     src/legacy/upload.py:14 (commit 2021-03-02), image shop:1.1 to 1.9
      visible since 2021-03-02 for: 14 people, since 2024 also agency X
      valid: yes. May: write into ALL storage places
```

## Who knew it?

Beside each real find stands who could see it, and since when: public, company, team, one person. It decides about the order, and about how far back you read the logs.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

---
name: terraform-modules
description: "Writes and runs infrastructure as code with Terraform or OpenTofu: modules, state, environments, reading plans, drift, imports, refactoring, tests and safe pipelines. Use when writing .tf files, when a plan wants to destroy or replace something, for locked or lost state, drift, secrets in state, splitting a large state, moving resources, or reviewing an infrastructure pull request."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Terraform and OpenTofu

Terraform compares three things: what you wrote, what it remembers (the state), and what really exists. Almost every accident happens because two of them do not fit, and somebody typed `yes` without reading. So the most important skill is not writing. It is **reading a plan**.

## When to use

- New infrastructure, or a module for others
- A plan that is strange, or wants to destroy something
- State: locked, lost, too large, with secrets
- Things that were made by hand should become code
- A pipeline for infrastructure
- For settings **inside** of servers, use `ansible-automation`

## Safety first

| Free to do | Needs a yes, with the plan shown |
|---|---|
| `fmt`, `validate`, `plan`, `test` with mocks, `state list`, `show` | `apply`, always with a **saved** plan |
| Reading | `destroy`, `state rm`, `state mv`, `import`, `force-unlock`, `-target` in production |

Four words in a plan mean: **stop and read**. `destroy`, `must be replaced`, `forces replacement`, and a number behind "to destroy" that is not 0.

Never open a state file and copy it into a chat. It contains secrets.

## Steps

### 1. What belongs together?

One state for what is changed together, by the same people, with the same risk. Network, data and programs are three. Test and production **never** share one. See [decisions](references/decisions.md).

### 2. State, before the first resource

Outside of your computer, encrypted, with versions, with a lock, and readable only for few. With S3, the lock must be switched on: `use_lockfile = true`.

### 3. Structure

```
modules/network/        main.tf variables.tf outputs.tf versions.tf README.md tests/
live/prod/network/      small: calls the module with values
live/test/network/
```

Versions of Terraform and the providers are written down, and `.terraform.lock.hcl` is in git.

### 4. Write

- `for_each` with names, and not `count` with numbers. With `count`, removing the first one moves **all** others.
- Variables have a type, a description and a check (`validation`). No default for things that one must think about.
- `prevent_destroy` on databases, buckets with data, keys. And protection against deletion at the cloud itself too.
- Tags for owner, purpose, cost, and "made by code" through the provider, for everything.
- Secrets not as a variable. Let the cloud make them, or use `ephemeral` values and write-only arguments, so that they do not get into the state.

### 5. Check before the plan

`terraform fmt -check`, `validate`, `tflint`, and one tool for safety (Trivy, Checkov). Tests with `terraform test`: with mocks in seconds, and for modules real ones in a test account.

### 6. Plan, and read it

```
terraform plan -out=tf.plan
terraform show -json tf.plan > plan.json && python3 scripts/plan_check.py plan.json
```

Then with your eyes:

1. The last line. Are these the numbers that you expected?
2. Each `-` and `-/+`. Is data on it? Does anybody reach it by this address?
3. Each `~` at rights, network and encryption
4. Things that you did **not** touch: drift, or a new provider

An explanation for each line. Without it, no apply.

### 7. Apply exactly this plan

`terraform apply tf.plan`. In the pipeline, with a yes from a second person for production. Not from a laptop.

### 8. Prove it

A second `plan` says "No changes". And the thing itself works, from the place of a user.

### 9. Drift

Each night a plan that only looks (`-detailed-exitcode`, code 2 means: there is a difference). Each difference gets a decision: into the code, or back.

## Done when

- The second plan is empty
- A second person has read the plan, with replacement and deletion explained
- State is outside, locked, with versions, and a restore of it was tried
- The module has a README, an example and a test

## Common mistakes

- `apply -auto-approve` from a laptop on Friday.
- One state for everything. A plan takes 20 minutes, and a mistake reaches everything.
- `-target` as a daily habit. Then code and truth drift apart.
- A module around **one** resource, with 60 variables. That is only a worse documentation.
- Renaming a resource, and being surprised that it is destroyed. Use a `moved` block.
- `ignore_changes` to make a message go away.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Terraform or OpenTofu, splitting, environments, modules, pipeline |
| [references/failures.md](references/failures.md) | Strange plan, state, import, moving, providers |
| [references/example.md](references/example.md) | A plan that wanted to replace the database |
| `scripts/plan_check.py` | Finds dangerous lines in a plan. Reads one file |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

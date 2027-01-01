# Terraform failures: sign, cause, proof, repair

## A. "Must be replaced", and you did not want that

The plan marks the reason with `# forces replacement`.

| Cause | Repair |
|---|---|
| A field that cannot be changed: name, zone, encryption, network | Really needed? If yes: new one beside it, move the data, then the old one away. `create_before_destroy` for things without data |
| The resource was renamed or moved into a module | `moved { from = ... to = ... }`. Then the plan says "has moved", and nothing happens |
| `count` and something was removed in the middle | `for_each`, with `moved` for each |
| Somebody changed it by hand | Take the value into the code, or back |
| The provider reads a value in another way after its update | Read its notes. Set the value as it is now |
| A value is "known after apply" | Something before it is changed. Follow the chain up |

## B. A change each time, and nobody changed anything

- The cloud writes the value in another way (order, capitals, spaces in JSON). `jsonencode`, sort lists, take the form of the cloud.
- Two places manage the same thing: rules inside of a security group **and** as own resources. Choose one.
- Something else changes it on purpose: autoscaling changes the number. **Here** `ignore_changes` is right, with a comment.
- `timestamp()` or random values in the code.

## C. State

| Sign | What now |
|---|---|
| `Error acquiring the state lock` | Somebody else works. The message names who and since when. **Ask.** Only if this run is certainly dead: `force-unlock ID`, with a yes |
| Apply died in the middle | `plan` again. What was made is mostly in the state. What is missing there: import |
| `errored.tfstate` lies in the folder | It could not save. `terraform state push errored.tfstate`, with a yes. Keep the file until the plan is clean |
| State is gone or damaged | The version before, from the storage. That is why it has versions |
| State is gone, without versions | Import, one by one, with `import` blocks. Days. Do **not** simply apply: it would make everything a second time |
| Something was deleted by hand | The plan wants to make it again. If that is wrong: take it out of the code |

Each change at the state: first `terraform state pull > backup.tfstate`, in a safe place, deleted afterwards.

## D. Taking over what exists

```hcl
import {
  to = aws_s3_bucket.reports
  id = "corp-reports-prod"
}
```

`terraform plan -generate-config-out=new.tf` writes a first version. It is too long: remove what is default. **Goal: a plan with 0 to change.** Only then apply the import. Begin with things without data.

## E. Splitting a state

1. Nobody applies. Say it.
2. Backup of both states.
3. In the new one: `import` blocks. In the old one: `removed { from = ... lifecycle { destroy = false } }`.
4. Plan of both. The old one says "will no longer be managed", and **not** "destroy". The new one: import, 0 changes.
5. First the new one, then the old one.

Try it with a copy in the test environment first.

## F. Errors when applying

| Sign | Cause |
|---|---|
| `AccessDenied`, and the plan worked | Plan only reads. Apply needs more rights. The message names the action |
| `already exists` | Made by hand, or in another state. Look first, then import |
| `Cycle` | Two things need each other. Security groups: rules as own resources |
| `for_each ... known only after apply` | Keys must be known before. Take names from the code as keys |
| Limits, `Throttling` | `-parallelism=5`. Or a state that is too large |
| Works the second time | Something needs time. A missing `depends_on`, mostly with rights |

## G. Secrets

`sensitive = true` hides them on the **screen**. In the state they are in clear text. So: who may read the storage of the state? Use `ephemeral` resources and write-only arguments where the provider offers them. A secret that was already in the state is in all its old versions. Change it.

Plan files contain them too. Do not keep them as an artifact that everybody can load.

## H. The provider

- New main version: read the guide for upgrades, test first, and alone in its own pull request.
- Another result on the laptop and in the pipeline: `.terraform.lock.hcl` is missing in git, or has only the hash for one system: `terraform providers lock -platform=linux_amd64 -platform=darwin_arm64`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# Example: "1 to add, 2 to change, 1 to destroy"

*Made up. The arithmetic is real.*

## 1. The pull request

> "Only clean up: better names, and a tag for cost."

7 lines changed. The plan at its end:

```
Plan: 1 to add, 2 to change, 1 to destroy.
```

A colleague has already approved it: "Looks good, only tags."

## 2. The checker

```
$ python3 scripts/plan_check.py plan.json
CRITICAL  aws_db_instance.orders            will be destroyed. It holds data
HIGH      aws_security_group.db             ingress changes, and the whole internet may enter
ok        1 to add, 2 to change, 0 to replace, 1 to destroy

1 critical, 1 high
```

An addition for a cleanup, and a deletion? Look at the details.

## 3. Line by line

```
  # aws_db_instance.orders will be destroyed
  # (because aws_db_instance.orders is not in configuration)
  # aws_db_instance.orders_primary will be created
```

"Better names": `orders` became `orders_primary`. For Terraform, this is another thing. It would delete the database with the orders of six years, and make an empty one.

Would something have stopped it?

| Protection | There? |
|---|---|
| `prevent_destroy` | No |
| Protection against deletion at the cloud | **Yes.** The apply would have failed |
| Final snapshot | `skip_final_snapshot = true`. So no |

One of three, and pure luck: somebody had clicked it on in the console years ago. It is not in the code. Anybody who cleans up that difference switches it off, and the next plan like this one goes through.

## 4. The second line

```
  ~ ingress {
      - cidr_blocks = ["10.20.0.0/16"]
      + cidr_blocks = ["0.0.0.0/0"]
```

Not in the pull request! Where does it come from? The module is used with `version = "~> 3.0"`. Yesterday, 3.4 came out, with a new default. So: a change of somebody else, and nobody would have seen it, because all looked at the 7 lines.

## 5. Repaired

```hcl
moved {
  from = aws_db_instance.orders
  to   = aws_db_instance.orders_primary
}
```

- Module version fixed to `3.3.2`. The change to 3.4 gets its own pull request, and the range is set by us.
- `prevent_destroy`, `deletion_protection = true`, `skip_final_snapshot = false` in the code

```
  # aws_db_instance.orders has moved to aws_db_instance.orders_primary
Plan: 0 to add, 1 to change, 0 to destroy.
```

One change: the tag, and the protections that are now in the code. That is what the pull request said.

## 6. What it would have cost

| | |
|---|---|
| Last automatic backup | 3:00. The apply was planned at 16:40 |
| Orders between: 13 h 40 min at about 55 an hour | 13.67 x 55 = **752 orders** |
| Time to restore 900 GB | about 3 h |

And the automatic backups are normally deleted **together** with the database, if nobody has chosen to keep them.

## 7. What changed in the team

1. The checker runs in the pipeline. `CRITICAL` stops, until a second person writes the name of the resource as a confirmation.
2. Fixed versions of modules. A tool suggests new ones, one by one.
3. In the template for pull requests: "Explain each line with destroy or replace."
4. Three names for databases in all environments had no `prevent_destroy`. Now they have.

The colleague who had approved it said: "I read the code, and not the plan." This sentence is now at the top of the guide.

## What to notice

- 7 harmless lines, and the plan told the truth.
- The second danger was not in the pull request at all.
- Three protections should exist, and not one by luck.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

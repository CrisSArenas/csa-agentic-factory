# Example: a key in the pipeline

*Made up. The arithmetic is real.*

## 1. The review

A team has asked: "Please look at our deployment." In the settings of the repository: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`. The policy behind it:

```json
{
  "Statement": [
    { "Effect": "Allow", "Action": ["s3:*", "lambda:*", "logs:*"], "Resource": "*" },
    { "Effect": "Allow", "Action": "iam:PassRole", "Resource": "*" }
  ]
}
```

"It can only do S3 and Lambda", says the team. "Nothing with administration."

```
$ python3 scripts/policy_check.py policy.json
CRITICAL  statement 2   iam:PassRole on every role. Together with lambda:createfunction this leads to any role
HIGH      statement 1   s3:* on every resource
HIGH      statement 1   lambda:* on every resource
HIGH      statement 1   s3:putbucketpolicy: opens a bucket
MEDIUM    statement 1   logs:* on every resource
```

## 2. Is that true?

With the permission of the owner, in the test account with the same settings:

1. Create a function, with the role `admin-automation`. It exists, for a job at night
2. Its code: make a new administrator
3. Call it

Four minutes. The key for "S3 and Lambda" is a key for everything.

Who can read this key? Everybody who may write to the repository can print it in a workflow: 34 people, and each of the 210 foreign packages that run during the build.

## 3. What does it need really?

Log of 90 days:

| Action | How often |
|---|---|
| `s3:PutObject`, `s3:ListBucket`, `s3:DeleteObject` on one bucket | 1,240 |
| `lambda:UpdateFunctionCode`, `GetFunction`, `PublishVersion`, `UpdateAlias` on 3 functions | 372 |
| `iam:PassRole` | **0** |
| Everything else | 0 |

7 actions of several hundred. And the dangerous one was never used. Somebody had added it in 2022, for "if we make new functions one day".

## 4. New

No key. A role, with a trust for exactly one environment:

```
sub = repo:corp/shop:environment:production
```

And rights:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": ["s3:PutObject", "s3:DeleteObject"], "Resource": "arn:aws:s3:::corp-shop-assets/*" },
    { "Effect": "Allow", "Action": "s3:ListBucket", "Resource": "arn:aws:s3:::corp-shop-assets" },
    { "Effect": "Allow",
      "Action": ["lambda:UpdateFunctionCode", "lambda:GetFunction", "lambda:PublishVersion", "lambda:UpdateAlias"],
      "Resource": ["arn:aws:lambda:eu-central-1:111122223333:function:shop-*"] }
  ]
}
```

First try: refused. `GetFunction` is asked with the version at the end: `function:shop-api:42`. The pattern `shop-*` fits. But one function is called `webshop-mail`. Name added by hand, and not a wider star.

## 5. Tests

| Test | Expected | Result |
|---|---|---|
| Release from `main`, environment `production` | works | works |
| The same from another branch | refused | refused |
| From a copy of the repository of a stranger | refused | refused |
| Create a function with `admin-automation` | refused | refused |
| Change the code of a function of another team | refused | refused |

## 6. Was the key already used by somebody else?

Log of 90 days by address: all from GitHub, except one: 3 calls from a home connection. A developer had copied it to his laptop, "to test something". He was asked, and it was true.

Key switched off on Monday. Nobody called for 14 days. Deleted.

## 7. And in the whole company?

The same search in all 62 repositories: 17 more keys. 5 of them with `PassRole` on everything. A template for the new way made the others quick: 40 minutes for each.

17 x 40 min = 680 min, so about a day and a half.

## What to notice

- "Only S3 and Lambda" was the whole house, because of one line that nobody used.
- The log said what was needed. Not the handbook, and not the team.
- Three of the five tests are refusals.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

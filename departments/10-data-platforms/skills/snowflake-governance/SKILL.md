---
name: snowflake-governance
description: "Designs and audits who can do and see what on Snowflake: roles, database roles, logins for people, services and AI agents, network policies, masking, row access policies, tags and data shares. Use when someone asks who has ACCOUNTADMIN, how to set up roles, how to hide personal data, why a user gets 'not authorized' or sees masked values, how to replace a service password or LEGACY_SERVICE user, or how to share data with another company."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Snowflake governance

Access on Snowflake fails in three quiet ways. A role nobody remembers still has rights. Data that is masked in one table is copied unmasked into the next. And a service logs in with the password of a person who left. None of these gives an error. So look for them on purpose, and prove every rule by trying to break it as the user it should stop.

## When to use

- Roles and grants for a new account, team or data product
- An audit: who are the admins, who can read personal data, which logins are weak
- Masking, row filters, tags, shares to other accounts
- A change of login: single sign-on, second factor, key pair, workload identity, network policy
- Not for the structure of databases and tables. Use `snowflake-design`
- Not for privacy law and deletion duties in general. Use `data-privacy`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `scripts/*.sql`, `show grants`, `describe`, `policy_references` | Every `grant` and `revoke` |
| `RECOMMEND_NETWORK_POLICY` and `EVALUATE_CANDIDATE_NETWORK_POLICY`: they only calculate | Switching on a network policy or authentication policy, for an account or a user |
| Policies on a copy with invented data | Changing or removing a policy on real data, even for a minute |
| | Disabling users, removing credentials, adding an account to a share |

**Lockout:** before you change login or network rules, have a second admin logged in on another device, a tested way in for emergencies, and the undo command on paper. Secrets, keys and tokens never appear in your report. Name the user and the credential, not the value.

## Steps

### 1. Look, with the smallest rights

Ask for the database roles `SECURITY_VIEWER`, `GOVERNANCE_VIEWER` and `USAGE_VIEWER` of the `SNOWFLAKE` database. `ACCOUNTADMIN` is not needed to look. Run:

| Script | Answers |
|---|---|
| `1_admins.sql` | Who can become an administrator, directly or through other roles? |
| `2_logins.sql` | Who logs in how, and who still uses only a password? |
| `3_credentials.sql` | Which keys and tokens exist, which are old, which never end? |
| `4_public_grants.sql` | What can every user read? |
| `5_tagged_columns.sql` | Which columns are marked as sensitive, but have no mask? |
| `6_shares.sql` | What leaves the account? |
| `7_unused_roles.sql` | Which roles did nobody use for 90 days? |

Sort the findings by "what could a stranger do with this today", and not by how many there are.

### 2. Give every identity the right type

- People: `type = person`, single sign-on with a second factor there, or password plus second factor.
- Programs: `type = service`. They cannot use a password at all. Prefer workload identity, then key pair, then a short token with one role.
- AI agents: `type = service_agent`. Policies can then see that an agent is asking, and can hide more.
- `legacy_service` is being removed. Find these users now, and check the date for your account.

### 3. Build roles in two layers

```
privileges -> access role (one schema, one level) -> job role -> people and services
```

Use **database roles** for the access layer, such as `PROD_SALES.PUBLISHED_READ`. They travel with the database. People get job roles only. Job roles are granted to `SYSADMIN`, or nobody can manage their objects. Nobody has `ACCOUNTADMIN` as the default role, and at least two people have it.

### 4. Decide grants in one place

Create schemas `with managed access`. Use future grants for new tables, and set them on **one** level only: as soon as a schema has future grants for tables, those of the database are ignored there.

### 5. Limit where logins come from

Let Snowflake propose a policy from real traffic, evaluate it, and repair it. Switch it on for one service user first, then for groups, and for the account last. A policy on a user replaces that of the account. It is not added to it.

### 6. Protect the data itself

1. Find sensitive columns: classification, then a person who checks.
2. Put a **tag** on them, and the masking policy on the tag. One policy for each data type.
3. Filter rows with a row access policy, simple if possible.
4. Write rules with `is_role_in_session('ROLE')`, so that inherited and secondary roles count.
5. Follow the data. Each table built from a protected one needs its own protection, because a pipeline role that sees clear values writes clear values.

### 7. Share with care

Share secure views of the published layer, never raw tables. Filter with the account of the reader, and test it with `simulated_data_sharing_consumer`. `current_role` and `current_user` are empty on the other side.

### 8. Prove it as the one who must be stopped

For each rule, two tests: the allowed role sees the value, the other one does not. Test the base table, each copy, and the view. Write down query and result.

### 9. Keep it

Everything above is code in git. Run the scripts each month. Compare with the last time, and ask about differences only.

## Done when

- Administrators are few, named, and have a second factor
- No service can log in with a password
- Every tagged column, also in copies, has a mask, and a test as the wrong role failed to read it
- Each share has an owner, a purpose and an end date
- The undo for each change is written down, and one way in for emergencies was tested

## Common mistakes

- Masking the source table only. The daily copy for the report is open.
- Granting to `PUBLIC` "for now".
- Testing a mask with an admin role, or with secondary roles switched on.
- Switching on a network policy for the account on Friday, with the office addresses only.
- Revoking a role that nobody uses, without asking about the yearly job.
- Giving a tool `ACCOUNTADMIN`, because its setup page says so.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You must choose a role model, a login method, a policy type or a way to share |
| [references/failures.md](references/failures.md) | Someone cannot get in, cannot see something, or sees too much |
| [references/example.md](references/example.md) | You want to see an audit with its report |
| `scripts/*.sql` | Step 1. They only read, and need a Snowflake account |

Not connected to or approved by Snowflake.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

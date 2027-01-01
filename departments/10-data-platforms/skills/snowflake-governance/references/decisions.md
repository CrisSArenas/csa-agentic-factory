# Governance decisions on Snowflake

## Which kind of role?

| Role | Choose it for | Know |
|---|---|---|
| Database role | Rights on objects of one database. Each schema gets `_READ` and, if needed, `_WRITE` | Nobody can switch to it. It works only when granted to an account role. A clone or share can take it along |
| Account role | Jobs: `ANALYST_SALES`, `SVC_DBT`. Also warehouses and account rights | Grant it to `SYSADMIN` |
| Direct grant to a user | A private test with one colleague | Hard to audit. Not for production |
| System roles | The work in their name: users in `USERADMIN`, grants in `SECURITYADMIN`, objects in `SYSADMIN` | Do not add your own rights to them |

**How many?** Start with read and write for each schema, and one role for each job. If every person has an own role, you have users twice. If one role fits everyone, you have no roles.

**Secondary roles** add up the rights of all roles of a user. That is practical for people, and it hides errors in tests. Creating objects always uses the primary role only.

## How should it log in?

| Who | First choice | Then | Avoid |
|---|---|---|---|
| People | Single sign-on, with the second factor at the identity provider | Password and a passkey or authenticator app | Password alone |
| Programs in a cloud, in Kubernetes, in CI with its own identity | Workload identity federation: nothing to store | Key pair, at least RSA 2048 bits, one for each program | Shared keys |
| Programs outside, or tools with no better option | Key pair, with the key in a secrets store | Programmatic access token: one role, short life | `legacy_service` with a password |
| AI agents | `service_agent` with workload identity or key pair | Token with one role | The login of the person who built it |

Facts for tokens: they end after 15 days by default and after 365 at most. Services must name a role, and by default must be under a network policy. Do not switch that off to make a setup page work. A `service_agent` needs no network policy by default, so give it one yourself.

Single sign-on users do not meet the second factor of Snowflake by default. Snowflake trusts the provider. If the provider does not ask for it, nobody does.

## Where does a network policy go?

| On | Effect | Use |
|---|---|---|
| Security integration | Strongest. Replaces the two below. Does not protect the internal stage | One connected tool with known addresses |
| User | Replaces the one of the account | Services, and administrators |
| Account | For everyone else | Last step |

They do not add up. An account policy for the office and a user policy for the data center means: that user comes from the data center **only**. A blocked address always wins against an allowed one. Build small network rules with a comment for each place, and put them together in the policy. Do not use the old lists of addresses inside the policy for new work.

Rules for private endpoints do not stop the public internet. Block `0.0.0.0/0` in addition, if that is what you mean.

## Hide, filter, or do not store?

| Need | Use | Price |
|---|---|---|
| Nobody needs the value | Do not load it | None |
| Some roles see it, others a fixed value | Masking policy on a tag | Enterprise edition. One policy per data type on a tag |
| People must join or count by it, but not read it | Mask with a keyed hash made in the pipeline | You protect the key. A plain hash of an email can be guessed |
| Each region sees its rows | Row access policy | Enterprise edition. Snowflake no longer answers `count(*)` from statistics |
| Many users and rules that change each week | Row access policy with a table of rights | Slower. Keep the table small, and protect it like a password list |
| An agent may see less than its owner | `is_agent_activated` in the policy | Works only if agents are marked as such |

Good to know:

- A policy directly on a column beats the one from a tag.
- A column cannot be in a masking policy and a row access policy as an argument at the same time.
- A row access policy filters reading. It does not stop inserts.
- A materialized view and a policy on its base table do not go together. Use a dynamic table, and protect that.
- `current_role()` looks at one role. `is_role_in_session()` also sees inherited and secondary roles.

## Tags: who sets them, and how far do they go?

| Way | Reaches | Use for |
|---|---|---|
| By hand or in the DDL | That object, and what is inside it | The few columns you know |
| Classification | Columns that look like names, emails, numbers | Finding. A person confirms |
| Propagation by dependency | Views and dynamic tables. Stays up to date | The normal case |
| Propagation by data movement | `insert`, `merge`, `copy`, CTAS. Set once, not updated later | Copies made by tasks |

Propagation and classification need Enterprise edition.

## How should data leave?

| Reader | Use | Who pays for queries |
|---|---|---|
| Another Snowflake account | Direct share of secure views | They do |
| Many readers, or other regions | Listing | See the docs |
| A company without Snowflake | Reader account | **You** do. Set a resource monitor |
| A tool that needs files | Export to their storage | You do, and you cannot take it back |

A share is live: what you change is visible at once, and new tables are **not** added by themselves. For policies on shared data, use a database role in the share and `is_database_role_in_session`.

## Checked

Checked on 2026-12-31: [access control](https://docs.snowflake.com/en/user-guide/security-access-control-overview), [best practices](https://docs.snowflake.com/en/user-guide/security-access-control-considerations), [future grants and managed access](https://docs.snowflake.com/en/user-guide/security-access-control-configure), [user types](https://docs.snowflake.com/en/user-guide/admin-user-management), [second factor](https://docs.snowflake.com/en/user-guide/security-mfa), [end of single passwords](https://docs.snowflake.com/en/user-guide/security-mfa-rollout), [key pair](https://docs.snowflake.com/en/user-guide/key-pair-auth), [access tokens](https://docs.snowflake.com/en/user-guide/programmatic-access-tokens), [workload identity](https://docs.snowflake.com/en/user-guide/workload-identity-federation), [authentication policies](https://docs.snowflake.com/en/user-guide/authentication-policies), [network policies](https://docs.snowflake.com/en/user-guide/network-policies), [policy advisor](https://docs.snowflake.com/en/user-guide/network-policy-advisor), [column security](https://docs.snowflake.com/en/user-guide/security-column-intro), [row access](https://docs.snowflake.com/en/user-guide/security-row-intro), [masking by tag](https://docs.snowflake.com/en/user-guide/tag-based-masking-policies), [tag propagation](https://docs.snowflake.com/en/user-guide/object-tagging/propagation), [classification](https://docs.snowflake.com/en/user-guide/classify-auto), [shares](https://docs.snowflake.com/en/user-guide/data-sharing-provider), [shares with policies](https://docs.snowflake.com/en/user-guide/data-sharing-policy-protected-data), [SNOWFLAKE database roles](https://docs.snowflake.com/en/sql-reference/snowflake-db-roles).

The dates for the end of passwords differ by account and can be extended. Read yours in the Strong Authentication Hub.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

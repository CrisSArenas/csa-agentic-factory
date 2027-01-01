# Governance failures: sign, cause, proof, repair

Commands here only read, unless it says **changes**.

## A. "Object does not exist or not authorized"

The message is the same for both on purpose. Check from the outside to the inside, as a role that can see grants:

```sql
show grants on table PROD_SALES.PUBLISHED.ORDERS;
show grants on schema PROD_SALES.PUBLISHED;
show grants to role ANALYST_SALES;
show grants to user JANE_DOE;
```

| Missing | Typical reason |
|---|---|
| `usage` on database or schema | Only `select` on the table was granted |
| `select` on a **new** table | No future grant. Or there is one for the database, and the schema has its own future grants for tables: then the one for the database is ignored |
| Everything, since last night | The table was replaced. Grants are gone without `copy grants` or future grants |
| Rights of a database role | It was never granted to an account role. Nobody can use it directly |
| Works in one tool, not in the other | One session has secondary roles switched on, and the other only the primary role |
| Can read, cannot create | Creating uses the primary role only |
| Grant fails, although you own the table | Schema with managed access. Ask the owner of the schema |

**Trap:** granting the next larger role because it "works then". Write down which single right was missing.

## B. Somebody cannot log in

```sql
select event_timestamp, client_ip, reported_client_type, first_authentication_factor, error_code, error_message
from table(snowflake.information_schema.login_history_by_user(user_name => 'SVC_BI', result_limit => 20))
order by event_timestamp desc;
```

| Sign | Cause | Repair |
|---|---|---|
| Fails from a new address | Network policy. It is checked **before** the login method | Add a small rule to the policy of this user |
| Started when a policy of the user was created | It replaced the one of the account | Put all needed places into the policy of the user |
| A service fails with a password | Its type is now `service`, which has no passwords | Key pair or workload identity. Do not look for a way back |
| A token is refused | Ended, or the user has no network policy, or the method is not in the authentication policy | `3_credentials.sql` shows status and end |
| A container service inside Snowflake is refused with error 390422 | It needs a network rule of type `compute_pool` | Add that rule |
| Nobody can log in | Policy for the account is wrong | The second admin session, or the admin with a policy of their own. Otherwise Snowflake Support |

The view `account_usage.login_history` has one year, but is up to 2 hours late.

## C. Sensitive data is readable

### In a copy

- **Sign:** `CUSTOMERS.EMAIL` is masked, and `CUSTOMER_DAILY.EMAIL` is not.
- **Cause:** a task or dynamic table runs with its owner role. If that role sees clear values, it writes clear values. The policy does not travel with the data.
- **Prove:** `5_tagged_columns.sql`, then read the copy as the wrong role.
- **Repair:** first close the copy: revoke reading or set the policy directly (**changes**). Then set the tag to propagate. Propagation by data movement happens when data moves, so copies that exist need the tag by hand.

### For a role that should see stars

| Cause | Check |
|---|---|
| A secondary role allows it | `select current_secondary_roles();` The rule works as written. Decide if it is written as meant |
| The policy is for text, and the column is a number | A tag needs one policy for each data type |
| A policy directly on the column wins against the tag | `policy_references` for that column |
| The table was cloned or moved to another database | The tag of the old schema or database does not reach it |
| A frozen part of a dynamic table was written before the policy existed | Put the policy on the dynamic table itself |

### In results, files and error tables

Results can be read again for 24 hours by the same **user**, also after changing the role. Files in a stage have no masks. An error table holds the original row, also of masked columns.

## D. Somebody sees too little

| Sign | Cause |
|---|---|
| Stars for an allowed job role | The rule uses `current_role()`, and the person works with another role that includes it. Use `is_role_in_session()` |
| No rows for anyone | Row access policy, and the table of rights is empty, or names differ in upper and lower case |
| No rows in the other company | The rule asks `current_role()`. In a shared object it is empty. Use a database role |
| Merge inserts duplicates after a row access policy was added | The pipeline role does not see the old rows, so it believes they are new. Allow the pipeline role in the policy |
| A dynamic table cannot refresh in parts any more | The policy uses a context function. Protect the dynamic table instead |

## E. Shares

| Sign | Cause | Repair |
|---|---|---|
| The new column or table is missing for the reader | New and recreated objects are not added by themselves | Grant it to the share again. Do not use `create or replace` on shared objects |
| `Non-secure object can only be granted to shares with "secure_objects_only" property set to false` | A normal view | Make it a secure view. Do not change the property to get rid of the message |
| One reader sees the rows of another | The filter for the account is missing or wrong | Close the share **now** (**changes**), then test with `simulated_data_sharing_consumer` |
| Nobody knows what a share is for | No owner | `6_shares.sql`, and ask for a purpose and an end date |

## F. Admin rights grow by themselves

- **Sign:** `1_admins.sql` shows people who reach `ACCOUNTADMIN` over three roles.
- **Cause:** an admin role was granted to a job role "for one day".
- **Repair:** cut the grant between the **roles**, not the user. Check first what the job role really used: `query_history` by role and type of query for 90 days.
- **Know:** `SECURITYADMIN` can grant anything to anybody. Count it as an administrator.

## G. Mistakes in an audit

| Mistake | Better |
|---|---|
| `SHOW` as a small role, and an empty list | It shows only what this role may see. Note the role in the report |
| Old grants counted as current | `deleted_on is null` |
| "Role is not used, so remove it" | The query history has one year. Ask about yearly jobs. First take it from the users, and delete it later |
| Testing as the owner | Test with a user who has one role only |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

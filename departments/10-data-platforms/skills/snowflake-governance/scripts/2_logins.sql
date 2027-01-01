-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: how does each user log in, and who is protected by a password only?
-- Reads only. Needs: database role SNOWFLAKE.SECURITY_VIEWER. The views are up to 2 hours late.
-- An empty type means the same as PERSON. Single sign-on shows no second factor here:
-- that one is asked by your identity provider, so check it there.
with logins as (
    select
        user_name,
        first_authentication_factor,
        second_authentication_factor,
        count(*)                                  as logins,
        count(distinct client_ip)                 as addresses,
        listagg(distinct reported_client_type, ', ') as clients,
        max(event_timestamp)                      as last_login
    from snowflake.account_usage.login_history
    where event_timestamp >= dateadd(day, -90, current_timestamp())
      and is_success = 'YES'
    group by 1, 2, 3
)
select
    u.name                                        as user_name,
    coalesce(u.type, 'PERSON (not set)')          as user_type,
    l.first_authentication_factor,
    l.second_authentication_factor,
    l.logins,
    l.addresses,
    l.clients,
    l.last_login,
    case
        when u.type = 'LEGACY_SERVICE' then 'service with a password: move to key pair or workload identity'
        when l.first_authentication_factor = 'PASSWORD' and l.second_authentication_factor is null
            then 'password only'
        when u.has_password and not coalesce(u.has_mfa, false) and l.user_name is null
            then 'has a password, no second factor, did not log in for 90 days'
        when u.has_password and l.first_authentication_factor <> 'PASSWORD'
            then 'uses a better way, but still has a password'
        else ''
    end                                           as look_at
from snowflake.account_usage.users u
left join logins l on l.user_name = u.name
where u.deleted_on is null
  and coalesce(u.disabled::string, 'false') = 'false'
order by iff(look_at = '', 1, 0), look_at, user_name;

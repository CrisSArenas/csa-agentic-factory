# Ansible failures: sign, cause, proof, repair

## A. Does not reach the server

| Sign | Look at |
|---|---|
| `UNREACHABLE` | `ssh -v` with the same user from the same machine. `-vvv` shows the complete command |
| `Permission denied` | Key, user (`ansible_user`), agent |
| `Host key verification failed` | New machine, or **another** machine with this address. Find out which. Do not simply switch the check off |
| `Missing sudo password` | `--ask-become-pass`, or the rule in sudoers |
| `/usr/bin/python: not found`, strange errors of modules | Python on the target is missing, or too old for this version of Ansible. Look into its table of supported versions |
| `Permission denied: /root/.ansible/tmp`, with `become_user` another normal person | Install `acl` on the target |
| Works for hours, and then hangs | Too many connections. Fewer `forks`, `ControlPersist` |

## B. Always `changed`

Run it twice with `--diff`, and look at what it says.

| Cause | Repair |
|---|---|
| `command` or `shell` | `changed_when`, `creates`, or a module |
| A template with a date or a changing order | Out with the date. `| sort`, `| dictsort` |
| Two tasks change the same line, one after the other | One of them must go |
| Something else changes it back: a package, a group policy, another tool | Who? Only one may manage it |
| Passwords: a new random salt each time | A fixed salt, or `update_password: on_create` |

## C. The wrong value

`ansible-inventory -i inventories/prod --host SERVER` shows what the inventory gives. In the playbook: `ansible.builtin.debug: var=x`.

| Cause |
|---|
| A variable in `vars/` of a role wins against the group. It should be in `defaults/` |
| The server is in two groups that both set it. Without `ansible_group_priority`, the alphabet decides |
| `set_fact` in an earlier play is still there |
| A dictionary is **replaced**, and not joined. Use `combine` |
| `yes`, `no`, `on`, `08`, `1.10`: YAML makes other things of them. Quotes |
| `when: my_var` with the text `"false"`. That is true. `| bool` |

## D. Handlers

- Did not run: a task later failed. Then the configuration is new, and the service still runs with the old one. On the next run, nothing is `changed`, so **it never restarts**. `force_handlers: true`, or `meta: flush_handlers` at the right place.
- Runs at the end, and the test before it looks at the old state: also `flush_handlers`.
- Same name in two roles: one wins.

## E. It broke in the middle

1. Which servers have the new state, and which the old? The end of the log shows it. `--limit @FILE.retry`, if switched on.
2. Which ones are still **out** of the load balancer? Bring healthy ones back first.
3. Can the playbook continue where it is? If it describes a state: repair the cause, run again.
4. Going back: the version before from git, the same way. So the role must be able to do that. Is there something that cannot go back (packages, data formats)?

## F. Slow

`ANSIBLE_CALLBACKS_ENABLED=profile_tasks` shows the time of each task.

| Cause | Repair |
|---|---|
| Collecting facts, 5 s for each server | `gather_facts: false`, or the smallest set |
| Many small files with `copy` in a loop | `synchronize`, or an archive |
| 5 at a time, for 400 servers | `forks` |
| One server hangs, and all wait | `timeout:` at the task, `async` with `poll` |
| `include_tasks` in a loop | One task with a loop |

## G. Dangerous places

Look for these in a review:

```
grep -rnE 'hosts: *all|ignore_errors: *(true|yes)|state: *latest|StrictHostKeyChecking|validate_certs: *(false|no)|rm -rf|NOPASSWD' .
```

- `rm -rf "{{ path }}/"`, and `path` is empty. Then it says `rm -rf /`. Use `file: state=absent`, and check the value with `assert`.
- `run_once` together with `serial`: runs **once for each wave**.
- `delegate_to: localhost` changes a file on the runner, 30 times at once.
- The playbook for the firewall closes its own way in.
- `--limit` forgotten. A question in the playbook for production: `assert` that `target` was set by hand.

## H. After an upgrade of Ansible

Modules moved into collections, and old syntax is an error now. The porting guide of each version has the list. Fix the versions in the runner (`requirements.txt`, `requirements.yml`, or an execution environment), so that everybody has the same.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

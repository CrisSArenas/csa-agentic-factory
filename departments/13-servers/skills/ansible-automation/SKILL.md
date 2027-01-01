---
name: ansible-automation
description: "Configures many servers the same way with Ansible: inventory, roles, variables, templates, handlers, vault, check mode, rolling changes and tests. Use when writing or repairing playbooks, for tasks that always show changed, for servers that differ, when a change must go to hundreds of machines safely, for secrets in playbooks, or when shell scripts over SSH became a mess."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Ansible

A playbook describes how a server should **be**, and not what should be done. If it is good, you can run it ten times, and the second run changes nothing. And it has one property that one should respect: it makes a mistake on 400 servers as quickly as on one.

## When to use

- The same setting on more than two servers
- Servers that should be equal and are not
- A playbook is slow, shows `changed` each time, or fails only on some
- A rolling change without a pause
- For creating machines and networks use `terraform-modules`. For switches and routers use `network-automation`

## Safety first

| Free to do | Needs a yes |
|---|---|
| `--syntax-check`, `ansible-lint`, `--list-hosts`, `--check --diff` in the test environment | Each run without `--check` in production |
| Writing | `--check` in production, if the playbook has `shell`, `command` or `raw` with changes. These are skipped, but own modules may not know check mode |

Before **every** run: `--list-hosts`. And `--diff` can show secrets: `no_log: true` or `diff: false` at these tasks.

## Steps

### 1. Inventory

```
inventories/prod/hosts.yml      inventories/test/hosts.yml
inventories/prod/group_vars/web.yml
```

Test and production are two folders, and never one file. In the cloud: a plugin that asks the cloud, by tags. Groups by purpose (`web`), place (`zone_a`), and stage.

### 2. Roles

One role, one thing: `nginx`, `users`, `backup_agent`. Each has defaults, tasks, handlers, templates, a README and a test. The playbook only says: these hosts get these roles.

### 3. Variables in few places

There are more than 20 places with an order of who wins. Use three: `defaults` of the role (may be changed), `group_vars`, `host_vars` (seldom). `vars` in a role and `-e` win almost always, and surprise people later.

### 4. Tasks that describe a state

```yaml
- name: Configuration of nginx
  ansible.builtin.template:
    src: nginx.conf.j2
    dest: /etc/nginx/nginx.conf
    owner: root
    mode: "0644"
    validate: nginx -t -c %s
    backup: true
  notify: Reload nginx
```

- Complete names of modules. `mode` in quotes.
- `validate`, where the program can check its file. A broken one then never gets to the server.
- `shell` only if there is no module. Then with `creates:`, or `changed_when:` and `failed_when:`.
- Handlers: **reload** instead of restart, where possible.

### 5. Secrets

From a store, with a lookup at the time of running. Or Ansible Vault, with the key not in the same git. `no_log: true` at each task that touches them.

### 6. Check

`ansible-lint`, then Molecule: a fresh container or a small machine, run the role, **run it again**, and the second time nothing may be `changed`. Then a real test of the result: does the port answer?

### 7. Run in waves

```yaml
- hosts: web
  serial: [1, "10%", "50%"]
  max_fail_percentage: 0
  pre_tasks:
    - name: Take out of the load balancer
  roles: [nginx]
  post_tasks:
    - name: Does it really answer?
      ansible.builtin.uri: { url: "http://localhost/ready", status_code: 200 }
      register: answer
      retries: 10
      delay: 3
      until: answer.status == 200
    - name: Back into the load balancer
```

If one fails, it stops. The rest still works in the old way.

### 8. Prove it

Second run: `changed=0`. One server looked at by hand. A request of a user.

### 9. Keep it true

Each night with `--check --diff`. A difference is an alert: somebody did something by hand. First only as a report, and later it repairs by itself.

## Done when

- The second run changes nothing
- The role is tested on a fresh machine in the pipeline
- A failing server stops the wave, and this was tried
- No secret in git, in the log or in the diff

## Common mistakes

- `hosts: all` in a playbook that lies around.
- `ignore_errors: true`, so that it gets green.
- `state: latest` for packages. Each run is then a small surprise.
- `lineinfile` ten times in one file. Take a template.
- A `when` with a number of the version at every second task. Make two files.
- Deleting a task, and believing that the thing is gone. It needs `state: absent`, once everywhere.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Not reachable, always changed, wrong value, slow |
| [references/decisions.md](references/decisions.md) | Ansible or something else, push or pull, structure, Vault |
| [references/example.md](references/example.md) | 180 servers, and a wave that stopped in time |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

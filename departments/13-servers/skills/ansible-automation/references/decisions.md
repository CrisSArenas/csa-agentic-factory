# Ansible decisions

## Is it the right tool?

| Task | Tool |
|---|---|
| Content of servers that live for long | Ansible |
| Creating machines, networks, databases in the cloud | Terraform |
| Servers that are never changed, only replaced | Ansible **while building the image** (Packer), and then nothing anymore |
| Programs in Kubernetes | GitOps |
| Thousands of Windows computers of people | Device management |
| One small thing, once, on 30 servers | `ansible web -m ... -a ... --check` is fine. But write it down |

Ansible and Terraform together: Terraform makes the machine and its tags, and Ansible finds it through the tags. Do not let one call the other.

## From where does it run?

| | Good | Bad |
|---|---|---|
| Laptop | Learning | Who did what? Which version? |
| **Pipeline** | History, check by a second person | The key to all servers is there. Protect it |
| AWX, Automation Platform | Rights for each job, plan by time, buttons for others | One more system to care for |
| `ansible-pull`: each server gets it itself | No key for all. Good for many machines behind walls | No order between servers. You need your own overview |

## Playbook or role or collection?

- Up to 100 lines, for one purpose: a playbook.
- Needed a second time: a role.
- Several teams: a collection with a version.

Foreign roles from Galaxy: read the code, fix the version in `requirements.yml`. Often, the 30 lines that you need are quickly written by yourself, and the foreign one has 900 for eleven systems.

## How do I say who wins?

| Value | Place |
|---|---|
| Sensible for everybody | `roles/x/defaults/main.yml` |
| For this environment or group | `inventories/prod/group_vars/` |
| For one machine | `host_vars/`. If this grows, something is wrong |
| For this one run | `-e`, and only for things such as a version |

Names with the role in front: `nginx_worker_connections`, and not `connections`. Variables are valid everywhere, and two roles with `port` will meet one day.

## Check mode: how far do I trust it?

It says what modules **would** do. It cannot know: `command` and `shell` (skipped), and tasks that need a result of earlier ones (a package that is not installed yet has no folder). So for a new server, it shows errors that are none. For an existing one, it is very good.

Use `check_mode: false` at tasks that only read and whose result is needed.

## Vault or a secret store?

| | |
|---|---|
| Ansible Vault | Simple, in git, encrypted. One key opens all. Changing it means: encrypt all files again, and old versions in git stay readable with the old key |
| Store (Vault of HashiCorp, secrets of the cloud, 1Password) | Short secrets, rights for each one, a log. Needs to be reachable while running |

Small team: the first. With rules from outside, or many teams: the second.

## How quick?

Default is 5 servers at once. `forks: 30` is fine on a normal machine. `pipelining = true` saves many SSH connections (`requiretty` in sudoers must be off). `gather_facts: false`, if nobody uses them, or `gather_subset: [min]`. Loops over packages: give the whole list to the module.

`strategy: free` lets each server run at its pace. Not for waves.

## Connection and rights

An own user for Ansible, with a key or better a short certificate, reachable only from the runner. `become: true` at the tasks that need it. `NOPASSWD` for this user is the normal case, so this key **is** root on all servers. It needs the same care as an administrator's password.

## Checked

Checked on 2027-01-01: [waves and limits](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_strategies.html), [check and diff](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_checkmode.html), [Vault](https://docs.ansible.com/ansible/latest/vault_guide/vault.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

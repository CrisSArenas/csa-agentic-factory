# Example: new TLS settings on 180 web servers

*Made up. The arithmetic is real.*

## 1. The task

An audit wants: no TLS below 1.2 on 180 web servers. One line in the nginx configuration. A colleague has a loop ready:

```
for h in $(cat hosts); do ssh $h "sed -i 's/TLSv1 TLSv1.1 //' /etc/nginx/nginx.conf && systemctl restart nginx"; done
```

It would work on most of them. The question is what happens with the rest.

## 2. Looking first

A playbook that only reads: which file, which line, which version?

| Group | Servers |
|---|---|
| Line in `nginx.conf`, as expected | 131 |
| Line is in another file, `conf.d/ssl.conf` | 28 |
| Both, and the second one wins | 9 |
| Line is different, written by hand | 11 |
| No nginx at all. It is Apache | 1 |
| **Sum** | 180 |

The loop would have been right for 131. For the other 49, it would have said nothing, because `sed` is satisfied also when it finds nothing. And the audit would have got the message "done".

## 3. The role

One template for the TLS part, the same file for all, and the old lines away:

```yaml
- name: TLS settings in one place
  ansible.builtin.template:
    src: tls.conf.j2
    dest: /etc/nginx/conf.d/00-tls.conf
    mode: "0644"
  notify: Reload nginx

- name: Old lines away
  ansible.builtin.replace:
    path: "{{ item }}"
    regexp: '^\s*ssl_protocols[^;]*;\s*\n'
    replace: ""
    backup: true
  loop: "{{ tls_old_files }}"
  notify: Reload nginx

- name: Is the complete configuration right?
  ansible.builtin.command: nginx -t
  changed_when: false

- name: Load it now
  ansible.builtin.meta: flush_handlers
```

Reload, and not restart: no connection is cut.

Test with Molecule: fresh machine, first run `changed=3`, second run `changed=0`. Then a real one: a connection with TLS 1.1 must fail, one with 1.2 must work.

## 4. The waves

`serial: [1, 5, "10%", "25%", "100%"]`, `max_fail_percentage: 0`. After each server the two connections as a test.

Each batch is a percentage of **all** hosts, so:

| Wave | Servers | Total | Result |
|---|---|---|---|
| 1 | 1 | 1 | good. Watched for a day |
| 2 | 5 | 6 | good |
| 3 | 10% of 179 = 17 | 23 | **one fails, stops** |

(179, because the one with Apache is on its own list.)

## 5. What failed?

Server `web-114`. `nginx -t` is fine, the reload is fine, and the test with TLS 1.2 fails: no answer.

The log: this server was asked only by **one** partner, a machine for parcels from 2013. It can only speak TLS 1.0. Our test was good, but at the same time the telephone rang.

What had happened with the loop? All 131 changed in four minutes, among them three more servers for the same partner. And the warehouse would have stood still on a Thursday before a holiday.

Now: one server back (the version before from git, `--limit web-114`, 40 seconds). Why did the **test** fail too? The configuration had a fixed list of ciphers, only for the old machine. TLS 1.2 found none that fits. So it was even two problems.

## 6. The decision

The four servers for this partner get their own small entrance, only reachable from his address, with an end date in three months. The owner of the risk signs it. The audit accepts that: one exception, with a reason, is better than a "done" that is not true.

The other 175: two hours later.

```
179 - 4 = 175 with the new settings, and 4 with an exception and a date
1 Apache by hand
```

## 7. What stays

- Each night `--check --diff`. In the first week: 6 servers where somebody had put the old line back, out of habit
- The list of the partners and what they can speak: it did not exist before

## What to notice

- Looking first showed that "one line" was five different cases.
- The wave stopped at 23 and not at 179.
- A tool that reports nothing is not a tool that did the work.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

---
name: firewall-rules
description: "Designs, reviews and cleans firewall rules, security groups and network ACLs so that only needed traffic passes, each rule has an owner, and changes do not lock anyone out. Use when a port must be opened, when rules have grown for years, for any-any rules, shadowed or unused rules, iptables, nftables, Windows Firewall, cloud security groups, or before an audit."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Firewall rules

A rule base is a list of promises: this may talk to that, because somebody needs it. After some years, nobody knows who needed it. Then there are 800 rules, one of them opens everything, and no one dares to delete anything. The way out is not courage. It is the log.

## When to use

- "Please open port X"
- A review, an audit, or a move to a new firewall
- Rules with any, old rules, rules without an owner
- Security groups and ACLs in the cloud
- Not for a connection that fails for an unknown reason. Use `network-troubleshooting`

## Safety first

| Free to do | Needs a yes, and an automatic way back |
|---|---|
| Exporting rules, counters and logs. The script | Each change, also "only" deleting an unused rule |
| Writing a proposal | Changing the order |

On a remote machine, the rule that lets **you** in comes first, and the timer that restores the old rules is running before you type. See `network-troubleshooting`, decisions. Test with a new connection.

## Opening something: the request

No rule without these seven. Ask for what is missing. Do not guess:

| Field | Bad | Good |
|---|---|---|
| From | "the office" | 10.20.10.0/24, or the group `shop-web` |
| To | "the server" | `db-orders`, 10.32.40.10 |
| Service | "the database port" | TCP 5432 |
| Why | "needed" | Shop reads orders |
| Owner | | Name of a **role** or team |
| Until | | Date, or "checked each year" |
| How do we test it? | | One test that must work, and one that must still be refused |

## Steps

### 1. Collect

Export the rules with their hit counters, and the log of at least 30 days (better 90, because of the month-end). Since when do the counters count?

### 2. Let the script read it

Bring the rules into a CSV with the columns `id,action,src,dst,service,hits,owner,comment`, in their order:

```
python scripts/rules_check.py rules.csv
```

It finds: any-any, rules that open administration to the internet, rules that are never reached because an earlier one covers them, doubled ones, rules without hits, and without an owner. It only reads the file.

### 3. Sort the work by danger

1. Administration open to the internet: remote desktop, SSH, databases, management pages
2. Any-any, and any to a complete zone
3. Outgoing: servers that may call every address
4. Rules that contradict each other
5. Unused rules and rules without an owner

### 4. Replace a wide rule without breaking things

The safe way for each any rule:

1. Switch on logging for it. Wait 30 days.
2. Group the log: who, where to, which service. Mostly, it is ten flows.
3. Ask an owner for each. Write exact rules **above** the wide one.
4. Watch what still reaches the wide one. Repeat until it is only noise.
5. Change it from allow to deny **with log**. Keep it for 30 days. Somebody calls? You see the exact line.
6. Delete it.

### 5. Delete unused rules in two steps

First switch off, and write the date into the comment. After 30 to 90 days, delete. Ask about things that happen once a year: audit, inventory, the emergency line, the switch to the second site.

### 6. Write it as code

Names instead of addresses, groups instead of lists, one file in git, a review by a second person, and a check in the build that refuses any-any. See `network-automation`.

### 7. Prove it

- What must work, works, from the real source
- What must not work, is refused. **This test is the one that is always forgotten**
- IPv6 too
- The log shows both

## Done when

- Each rule has an owner, a reason and a date
- The last rule denies and logs. Incoming **and** outgoing
- The script finds nothing of the first three groups
- Somebody has a date for the next review

## Common mistakes

- "Let's open everything for a moment, to test." In three years it is still there.
- Ports opened for the answer, on a firewall that remembers connections. Not necessary.
- On one that does **not** remember (network ACLs): the answer ports were forgotten.
- Allowing by port 443, and believing that this is only websites. Everything goes through 443.
- A rule for a person's address at home. It changes, and then belongs to a stranger.
- Only looking at incoming traffic. Stolen data leaves through outgoing.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Groups or ACL, outgoing, order, remote access, kinds of firewalls |
| [references/failures.md](references/failures.md) | It should work and does not, or the other way round |
| [references/example.md](references/example.md) | Cleaning a rule base with 312 rules |
| `scripts/rules_check.py` | Reads a CSV with rules |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

# The first four zones

Not 400. These four stop most of what happens after the first computer was taken.

| | Zone | Why | Work |
|---|---|---|---|
| 1 | **Administration**: domain, virtualization, backup, network devices, reachable only from administration computers | Whoever gets here has won | Weeks |
| 2 | **Laptops cannot reach each other** | Ransomware jumps exactly here | Days: firewall on the laptops by policy, or private VLAN |
| 3 | **Devices**: printers, cameras, doors, heating | Old, no updates | Weeks |
| 4 | **Servers by importance**, outgoing only by list | Stops orders and data going out | Months, step by step |

Then: halls apart, guests apart (mostly done), suppliers over a jump computer.

## The way

1. **Listen** for four weeks: flows between planned zones. Month end too
2. From it a table: who needs what. Ask the owner for each line that nobody knows
3. Rules in "only log" mode. What would have been refused?
4. Explain or allow the rest. Two weeks without surprises
5. Refuse, in a calm hour, with somebody who knows the program at the phone
6. Way back: one switch, tried
7. After a week: take away temporary rules
8. Trial from inside: table with expected and real

One zone after the other. Zone 2 first: little work, large effect.

## Backup, as its own thing

Not in the domain. Its own accounts, its own second factor. It fetches, and nobody can push or delete. Plus the copy that cannot be changed. See `backup-and-restore`.

## Where is the wall made?

| | For |
|---|---|
| Firewall between VLANs | Few zones, simple to see |
| Firewall on each machine, steered centrally | Laptops, servers of one zone among each other |
| In the virtualization or cloud: security groups | Servers there |
| Access by identity instead of by net | People to programs. `vpn-zero-trust` |

## Halls

```
office | wall | jump computer with second factor and recording | wall | halls | cells by line
```

Data out: the hall sends, nobody fetches. Updates: by hand, or over a checked place. Talk with the people who run the machines **before** the first rule. They know the one connection that runs only at the change of the year.

## When is it enough?

When the sentence is true: "If a laptop is taken, we lose this laptop, and what this person could do. Not more." Then the next euro is better spent on login and backup.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*

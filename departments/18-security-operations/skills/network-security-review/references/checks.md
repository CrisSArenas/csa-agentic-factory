# Questions, zone by zone

## Outside

1. List of addresses and names: provider, domains, certificates (public lists), clouds
2. Each open port: program, version, owner, reason
3. Administration pages reachable? Of the firewall, VPN, virtualization, cameras?
4. Edge devices: firmware, end of support, last update, local accounts, second factor
5. Remote access: who, second factor, device known?
6. Names that lead nowhere

## Inside: from a desk

| To | Should |
|---|---|
| Other laptops: 445, 3389, 5985, 22 | No |
| File and print servers | Only these ports |
| Domain controllers: 53, 88, 389/636, 445 | Yes, needed |
| The same: 3389, 5985 | No |
| Databases | No |
| Administration of switches, virtualization, storage, backup | No |
| Cameras, doors, heating | No |
| Halls | No |

## Inside: from a server

- To the internet: only the list
- To other servers: only what is needed
- To laptops: no

## Protocols that help attackers

LLMNR and NetBIOS names: off. SMB without signing: off. IPv6 that nobody cares for: a stranger can play router. Protection at the switch: DHCP snooping, RA guard, ARP inspection. Telnet, old SNMP with `public`: off. Plain text logins.

## Rules

Read with `rules_check.py` from `firewall-rules`: everything to everybody, without use, without an owner, without an end.

## Wi-Fi

Employees with certificates, guests only to the internet and not to each other, devices apart. Old common password: who knows it? Everybody who left.

## DNS

Only own resolvers allowed to go out. DNS over other ways (DoH) from laptops: known and decided. Log with the name of the machine. Protection against known bad names.

## Seeing

| | |
|---|---|
| Flows | From firewalls and core switches, 90 days |
| Zeek | At the crossings: who with whom, which protocol, certificates, files |
| Suricata | Known signs |
| Encrypted | One sees names, sizes, times. That is mostly enough |

## Reading commands

```
nmap -sT -T2 --top-ports 100 10.20.30.0/28        # only with a yes, slowly, own net
ss -ltnup                                          # what this server offers
Get-NetTCPConnection -State Listen
Get-SmbServerConfiguration | Select RequireSecuritySignature, EnableSMB1Protocol
```

## Checked

Checked on 2027-01-01: [Zeek](https://docs.zeek.org/en/current/), [Suricata](https://docs.suricata.io/en/latest/), [zero trust (NIST SP 800-207)](https://csrc.nist.gov/pubs/sp/800/207/final).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
